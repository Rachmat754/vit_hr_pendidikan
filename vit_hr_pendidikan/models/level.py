from odoo import models, fields, api, _

class VitLevel(models.Model):
    _name = "vit.level"
    name = fields.Char(required=True, copy=False, string=_("Name"))