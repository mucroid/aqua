# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Hide Taxes in Sales, Purchase, Invoice, Bills | Sale Order Hide Tax | Purchase Order Hide Tax | Invoice Hide Tax",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "version": "16.0.1",
    "category": "Extra Tools",
    "license": "OPL-1",
    "summary": """
sales hide tax module, purchase remove tax app,
invoice invisible tax odoo, vendor bills hide tax,
sales order disable tax, purchase order remove tax,
so hide tax, po hide tax odoo
""",
    "description": """
This module useful to hide or remove taxes on sales,
purchases, invoices, and bills form view and print reports.
sales hide tax module, purchase remove tax app,
invoice invisible tax odoo, vendor bills hide tax,
sales order disable tax, purchase order remove tax,
so hide tax, po hide tax odoo
""",
    "depends": ["sale_management", "purchase"],
    "data": [
        "reports/sh_remove_taxes_templates.xml",
        "views/res_config_settings.xml",
        "views/sale_order_view.xml",
        "views/purchase_order_view.xml",
        "views/account_move.xml",
        "reports/account_report.xml",
        "reports/sale_order_report.xml",
        "reports/purchase_order_report.xml",
    ],
    "images": ["static/description/background.png", ],
    "auto_install": False,
    "installable": True,
    "application": True,
    "price": 20,
    "currency": "EUR"
}
