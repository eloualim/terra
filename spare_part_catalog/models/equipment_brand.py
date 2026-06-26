from odoo import fields, models


class EquipmentBrand(models.Model):
    _name = 'equipment.brand'
    _description = 'Equipment Brand'
    _order = 'name'

    name = fields.Char(string='Brand Name', required=True)
    code = fields.Char(string='Code')
    active = fields.Boolean(string='Active', default=True)
    equipment_model_ids = fields.One2many(
        'equipment.model', 'equipment_brand_id',
        string='Equipment Models'
    )
