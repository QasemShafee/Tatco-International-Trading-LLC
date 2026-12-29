{
    'name': 'Custom Product Label Printing',
    'version': '20.0.1.0.0',
    'category': 'Inventory',
    'summary': 'Advanced product label printing with VAT and barcodes',
    'author': 'Qasem Shafee',

    'description': """
        Custom Product Label Printing for Odoo 20.

        Features:
        - Automatic product information
        - Automatic record names
        - Production and expiration dates
        - Country of origin
        - Batch references
        - Automatic VAT calculation
        - VAT-inclusive and VAT-exclusive prices
        - Code 128 barcode generation
        - Multiple label copies
        - Custom paper format
        - Role-based access permissions
        - No mandatory lot tracking
    """,

    'depends': [
        'product',
        'stock',
        'account',
        'web',
    ],

    'data': [
        'security/ir.access.csv',
        'views/product_label_views.xml',
        'reports/paper_format.xml',
        'reports/product_label_report.xml',
        'reports/report_actions.xml',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
