from odoo import models, fields, api
from odoo.exceptions import ValidationError

class RentalOffer(models.Model):
    _name = 'rental.offer'
    _description = 'Rental Offer'
    _rec_name = 'offer_name'
    _order = 'valid_from desc'

    offer_name = fields.Char(string='Offer Name', required=True)
    offer_description = fields.Text(string='Description', required=True)
    discount_percent = fields.Float(string='Discount Percentage (%)', required=True)
    
    valid_from = fields.Datetime(string='Valid From', required=True, default=fields.Datetime.now)
    valid_to = fields.Datetime(string='Valid To', required=True)
    active = fields.Boolean(string='Active', default=True)
    
    equipment_id = fields.Many2one('rental.equipment', string='Equipment', required=True)
    
    @api.constrains('discount_percent')
    def _check_discount(self):
        for record in self:
            if record.discount_percent < 0:
                raise ValidationError("Discount cannot be negative!")
            if record.discount_percent > 100:
                raise ValidationError("Discount cannot exceed 100%!")
    
    @api.constrains('valid_from', 'valid_to')
    def _check_dates(self):
        for record in self:
            if record.valid_to < record.valid_from:
                raise ValidationError("End date cannot be before start date!")