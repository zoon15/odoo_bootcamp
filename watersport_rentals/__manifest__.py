{
    'name': 'Watersports Rental',
    'version': '1.0',
    'category': 'Services',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/equipment_views.xml',
        'views/booking_views.xml',
        'views/menu_views.xml',
    ],
    'application': True,
    'installable': True,
}