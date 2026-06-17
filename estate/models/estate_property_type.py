from odoo import api, models, fields

class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Estate Property Types"

    name = fields.Char(required=True)

    _unique_type_name = models.Constraint("UNIQUE(name)", "The property type must be unique")

    property_ids = fields.One2many("estate.property", "property_type_id")