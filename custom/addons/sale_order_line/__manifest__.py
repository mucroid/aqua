# -*- coding: utf-8 -*-
{
    'name': "Sale Order Line",
    'author': "Kamil Shahzad",
    'website': "https://www.yourcompany.com",
    'category': 'Uncategorized',
    'version': '0.11',
    'depends': ['base', 'sale', 'purchase', 'account'],

    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'report/existing_invoice_report.xml',
        'views/templates.xml',
        'report/invoice_template.xml',
        'report/purchase_report.xml',
    ],
}
