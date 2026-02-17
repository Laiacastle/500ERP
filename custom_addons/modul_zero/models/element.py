from odoo import models, fields

class ModulZeroElement(models.Model):
    _name = "modul.zero.element"
    _description = "Element"

    name = fields.Char(required=True)
    description = fields.Text()
