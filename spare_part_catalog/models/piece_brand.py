from odoo import fields, models


class PieceBrand(models.Model):
    _name = 'piece.brand'
    _description = 'Spare Part Brand'
    _order = 'name'

    name = fields.Char(string='Brand Name', required=True)
    code = fields.Char(string='Code')
    active = fields.Boolean(string='Active', default=True)
