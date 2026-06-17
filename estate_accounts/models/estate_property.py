from odoo import, fields 

class EstateProperty(models.Model):
    _inherit = "estate.property"

    def sell_property(self):

        for record in self:

            self.env["account_move"].create({
                "partner_id": record.buyer_id.id,
                "move_type": "out_invoice",
                "invoice_line_ids": [
                    fields.Command.create({
                        "name": "6% commission",
                        "quantity": 1,
                        "price_unit": record.selling_price * 0.06,
                    })
                    fields.Command.create({
                        "name": "Property price",
                        "quantity": 1,
                        "price_unit": record.selling_price*0.06,
                    })
                    fields.Command.create({
                        "name": "Adminstration fee",
                        "quantity": 1,
                        "price_unit": 100,
                    })
            ]
        })


    
    