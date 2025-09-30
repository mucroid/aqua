# -*- coding: utf-8 -*-

{
    "name": "OMaintenance",
    "version": "1.0",
    "depends": ['maintenance', 'mail', 'sale_management',
                'website', 'stock'],
    "author": "Sdatacave",
    'website': 'https://sdatacave.com/',
    'sequence':1,
    "category": "Specific module",
    'icon': '/sdc_maintenance/static/src/img/icon.png',
    'summary': 'maintenance, Equipment, Repair, Machine, Corrective maintenance',
    "description": """
        Open maintenance management system module allow you to manage 
        preventives and corrective maintenance without limit.""",

    'data': [
        'security/cmms_security.xml',
        'security/ir.model.access.csv',
        'views/maintenance_request_views.xml',
        'data/maintenance_sequence.xml',
        'views/maintenance_views.xml',
        'views/config_settings_views.xml',
        'views/error_template.xml',
        'views/succes_template.xml',
        'views/website_templates.xml',
        'controllers/intervention.xml',
        'controllers/pm.xml',
        'controllers/cm.xml',
        'controllers/wo.xml',
        'report/wo_template.xml',
        'report/cm_template.xml',
        'report/pm_template.xml',
        'report/intervention_template.xml',
        'report/equipment_template.xml',
        'report/report_menu.xml',
        'views/maintenance_menu.xml',

    ],
    'images': ['static/description/thumb.jpg'],
    'price': 400.00,
    'currency': 'EUR',
    'demo_xml': [],
    'installable': True,
    'active': False,
    'live_test_url': 'https://youtu.be/xMWH9SreWwg',
}
