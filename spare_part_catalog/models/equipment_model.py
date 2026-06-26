from odoo import fields, models


class EquipmentModel(models.Model):
    _name = 'equipment.model'
    _description = 'Equipment Model'
    _order = 'name'

    name = fields.Char(string='Model Name', required=True)
    code = fields.Char(string='Code')
    equipment_brand_id = fields.Many2one(
        'equipment.brand', string='Equipment Brand',
        required=True
    )
    active = fields.Boolean(string='Active', default=True)
