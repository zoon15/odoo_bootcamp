from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta
import random

class RentalBooking(models.Model):
    _name = 'rental.booking'
    _description = 'Rental Booking'
    _rec_name = 'customer_name'

    # Customer Info
    customer_name = fields.Char(string='Customer Name', required=True)
    customer_age = fields.Integer(string='Age', required=True)
    customer_phone = fields.Char(string='Phone', required=True)
    experience_level = fields.Selection([
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], string='Experience', required=True)
    
    # Rental Info
    equipment_id = fields.Many2one('rental.equipment', string='Equipment', required=True)
    duration_hours = fields.Integer(string='Hours', default=1, required=True)
    booking_date = fields.Datetime(string='Booking Date', default=fields.Datetime.now)

    @api.constrains('customer_phone')
    def _check_phone(self):
        for record in self:
            if record.customer_phone:
                phone = record.customer_phone.replace(' ', '').replace('-', '').replace('+', '')
            if not phone.isdigit():
                raise ValidationError("Invalid phone number! Please enter only numbers (and optionally +, -, or spaces).")            
            if len(phone) < 7:
                raise ValidationError("Invalid phone number! Please enter a valid phone number with at least 7 digits.")
    


    @api.constrains('booking_date', 'duration_hours', 'equipment_id')
    def _check_double_booking(self):
        for booking in self:
            if not booking.booking_date or not booking.duration_hours:
                continue
        
        # Calculate end time
        end_time = booking.booking_date + timedelta(hours=booking.duration_hours)
        
        # Find any conflicting bookings
        conflicting = self.search([
            ('equipment_id', '=', booking.equipment_id.id),
             ('id', '!=', booking.id),
              ('state', '!=', 'cancelled'),
              ])
        
        for other in conflicting:
            if not other.booking_date:
                continue
            
            other_end = other.booking_date + timedelta(hours=other.duration_hours)
        
            # Check if times overlap
            if booking.booking_date < other_end and end_time > other.booking_date:
                raise ValidationError(
                    f"{booking.equipment_id.name} is already booked:\n"
                    f"• Date/Time: {other.booking_date.strftime('%Y-%m-%d %H:%M')}\n"
                    f"Please choose a different time."
                )
    # Weather Conditions (Auto-generated, hidden from user)
    wind_speed = fields.Float(string='Wind Speed (km/h)', compute='_generate_weather', store=True)
    water_condition = fields.Selection([
        ('calm', 'Calm'),
        ('moderate', 'Moderate'),
        ('harsh', 'Harsh'),
    ], string='Water Condition', compute='_generate_weather', store=True)
    
    # Risk Assessment (computed)
    risk_score = fields.Integer(string='Risk Score', compute='_compute_risk', store=True)
    risk_result = fields.Selection([
        ('approved', 'APPROVED - Low Risk'),
        ('caution', 'ALLOW WITH CAUTION - Moderate Risk'),
        ('rejected', 'REJECTED - High Risk'),
    ], string='Risk Decision', compute='_compute_risk', store=True)
    
    # Status
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft')
    
    total_price = fields.Float(string='Total Price', compute='_compute_price')
    
    @api.depends('equipment_id')
    def _generate_weather(self):
        """Generate random weather for workshop purposes"""
        for record in self:
            # Random wind speed between 20 and 30 km/h
            record.wind_speed = random.randint(20, 30)
            
            # Random water condition
            water_options = ['calm', 'moderate', 'harsh']
            record.water_condition = random.choice(water_options)

    @api.depends('wind_speed', 'experience_level', 'water_condition', 'customer_age', 'equipment_id')
    def _compute_risk(self):
        for record in self:
            if record.equipment_id and record.customer_age < record.equipment_id.age_limit:
                record.risk_score = 99
                record.risk_result = 'rejected'
                continue
            # Calculate points
            points = 0
            
            # Wind points
            if record.wind_speed <= 20:
                points += 0
            elif 21 <= record.wind_speed <= 25:
                points += 2
            else:  # > 25
                points += 5
            
            # Experience points
            if record.experience_level == 'advanced':
                points += 0
            elif record.experience_level == 'intermediate':
                points += 1
            else:  # beginner
                points += 3
            
            # Water points
            if record.water_condition == 'calm':
                points += 0
            elif record.water_condition == 'moderate':
                points += 2
            else:  # harsh
                points += 5

            if points <=3:
                record.risk_result = 'approved'
            elif points<= 7:
                record.risk_result = 'caution'
            else:
                record.risk_result = 'rejected'
    
    @api.depends('equipment_id', 'duration_hours')
    def _compute_price(self):
        for record in self:
            record.total_price = record.equipment_id.price_per_hour * record.duration_hours
 
    
    @api.constrains('risk_result')
    def _prevent_rejected_bookings(self):
        for record in self:
            if record.risk_result == 'rejected':
                raise ValidationError("The booking cannot be completed due to high risk conditions. ")

    