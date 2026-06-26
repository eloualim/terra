from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    piece_brand_id = fields.Many2one(
        'piece.brand', string='Spare Part Brand',
        help='Brand of the spare part'
    )
    oem_reference = fields.Char(
        string='OEM Reference',
        help='Original Equipment Manufacturer reference'
    )
    supplier_reference = fields.Char(
        string='Supplier Reference',
        help='Supplier reference code'
    )
    old_reference = fields.Char(
        string='Old Reference',
        help='Previous or obsolete reference code'
    )
    is_spare_part = fields.Boolean(
        string='Is a Spare Part',
        default=True,
        help='Check if this product is a spare part'
    )
    equivalent_product_ids = fields.Many2many(
        'product.template',
        'piece_equivalent_rel',
        'product_id',
        'equivalent_id',
        string='Equivalent Products',
        help='Products that can replace this one'
    )
    compatibility_ids = fields.One2many(
        'product.compatibility', 'product_tmpl_id',
        string='Equipment Compatibilities'
    )

    @api.constrains('equivalent_product_ids')
    def _check_equivalent_not_self(self):
        for record in self:
            if record.id in record.equivalent_product_ids.ids:
                raise ValidationError(
                    _('A product cannot be equivalent to itself.')
                )

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        if not self.env.context.get('_skip_equiv_sync'):
            for record in records:
                if record.equivalent_product_ids:
                    added = set(record.equivalent_product_ids.ids)
                    self._sync_equivalent_reciprocals(
                        record.id, added, set()
                    )
        return records

    def write(self, vals):
        if 'equivalent_product_ids' in vals and not self.env.context.get(
            '_skip_equiv_sync'
        ):
            old_sets = {
                r.id: set(r.equivalent_product_ids.ids)
                for r in self
            }
        result = super().write(vals)
        if 'equivalent_product_ids' in vals and not self.env.context.get(
            '_skip_equiv_sync'
        ):
            for record in self:
                old_set = old_sets[record.id]
                new_set = set(record.equivalent_product_ids.ids)
                added = new_set - old_set
                removed = old_set - new_set
                if added or removed:
                    self._sync_equivalent_reciprocals(
                        record.id, added, removed
                    )
        return result

    @api.model
    def _sync_equivalent_reciprocals(
        self, product_id, added_ids, removed_ids
    ):
        for equiv_id in added_ids:
            self.with_context(_skip_equiv_sync=True).browse(equiv_id).write(
                {'equivalent_product_ids': [(4, product_id)]}
            )
        for equiv_id in removed_ids:
            self.with_context(_skip_equiv_sync=True).browse(equiv_id).write(
                {'equivalent_product_ids': [(3, product_id)]}
            )
