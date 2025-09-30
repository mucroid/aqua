# -*- coding: utf-8 -*-
##############################################################################
#
# Cronquotech
# Copyright (C) 2021-Today (https://cronquotech.odoo.com)
#
##############################################################################
{
    "name": "Remove Support, Documentation, Shortcut and My Odoo.com account menu "
            "| Hide Documentation, Support and Shortcut Menu",
    "version": "16.0.0.0.0",
    "description": """
            This module remove extra menu from user accounts menu, 
            Remove Support, Documentation, Shortcut and My Odoo.com account menu
    """,
    'author': 'Cronquotech',
    'support': 'cronquotech@gmail.com',
    'website': "https://cronquotech.odoo.com",
    "category": "Website",
    'summary': "Remove Extra menu "
               "| Hide Extra Menu "
               "| Remove Support Menu "
               "| Remove  Documentation Menu"
               "| Remove Shortcut Menu"
               "| Remove  My Odoo.com account menu",
    "depends": ["base", "web"],
    'license': 'OPL-1',
    'price': 2.00,
    'currency': "USD",
    "data": [],
    'assets': {
        'web.assets_backend': [
            'cqt_hide_extra_menu/static/src/js/hide_extra_menu.js',
        ],
    },
    'images': [
        'static/description/banner.png',
    ],
    'installable': True,
    'auto_install': False,
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
