from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ProductCompatibility(models.Model):
    _name = 'product.compatibility'
    _description = 'Product Equipment Compatibility'
    _rec_name = 'product_tmpl_id'
    _order = 'product_tmpl_id'

    product_tmpl_id = fields.Many2one(
        'product.template', string='Product',
        required=True, ondelete='cascade'
    )
    equipment_brand_id = fields.Many2one(
        'equipment.brand', string='Equipment Brand',
        required=True
    )
    equipment_model_id = fields.Many2one(
        'equipment.model', string='Equipment Model',
        required=True,
        domain="[('equipment_brand_id', '=', equipment_brand_id)]"
    )
    version = fields.Char(string='Version')
    year_from = fields.Integer(string='Year From')
    year_to = fields.Integer(string='Year To')
    notes = fields.Text(string='Notes')
    active = fields.Boolean(string='Active', default=True)

    @api.constrains('equipment_brand_id', 'equipment_model_id')
    def _check_model_belongs_to_brand(self):
        for record in self:
            if record.equipment_model_id.equipment_brand_id != record.equipment_brand_id:
                raise ValidationError(_(
                    'The equipment model "%s" does not belong to brand "%s".',
                    record.equipment_model_id.name,
                    record.equipment_brand_id.name
                ))

    _sql_constraints = [
        (
            'unique_product_model',
            'unique(product_tmpl_id, equipment_brand_id, equipment_model_id)',
            'A compatibility entry for this product with the same equipment brand '
            'and model already exists.'
        ),
    ]
