{
    'name': 'Spare Part Catalog',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Manage spare parts catalog with brands, equivalences and equipment compatibility',
    'description': """
        This module adds a spare part catalog layer on top of Odoo products.
        - Spare part brands
        - Equipment brands and models
        - Part equivalences (bidirectional)
        - Equipment compatibility tracking
    """,
    'author': 'Terra',
    'website': '',
    'depends': ['product', 'stock', 'sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/piece_brand_views.xml',
        'views/equipment_brand_views.xml',
        'views/equipment_model_views.xml',
        'views/product_compatibility_views.xml',
        'views/product_template_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
