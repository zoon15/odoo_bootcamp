from odoo import models, fields

class RentalEquipment(models.Model):
    _name = 'rental.equipment'
    _description = 'Rental Equipment'
    _rec_name = 'name'

    name = fields.Char(string='Equipment Name', required=True)
    age_limit = fields.Integer(string='Minimum Age', required=True, default=18)
    price_per_hour = fields.Float(string='Price per Hour ($)', required=True)
    available_quantity = fields.Integer(string='Available Quantity', default=1)
    description = fields.Text(string='Description')
    image = fields.Binary(
        string='Image',
        attachment=True,
        help='Upload an image of the equipment.')
    
    booking_ids = fields.One2many('rental.booking', 'equipment_id', string='Bookings')