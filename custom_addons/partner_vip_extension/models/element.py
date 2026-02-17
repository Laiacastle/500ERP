from odoo import models, fields

class PartnerVipExtensionElement(models.Model):
    _name = "partner.vip.extension.element"
    _description = "Element"

    name = fields.Char(required=True)
    description = fields.Text()
