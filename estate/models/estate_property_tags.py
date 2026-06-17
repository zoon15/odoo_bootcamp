from odoo import api, models, fields

class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Estate Property Tags"

    name = fields.Char(required=True)

    _unique_tag_name = models.Constraint("UNIQUE(name)", "The property tag must be unique")

    color = fields.Integer("Color")