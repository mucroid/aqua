# -*- coding: utf-8 -*-
##############################################################################
#
#    Shinefy Technologies Pvt. Ltd.
#    Copyright (C) 2022 Shinefy Technologies.
#    Author: Shinefy Technologies
#    
#    For Module Support : shinefytech@gmail.com  or Skype : shinefytech@gmail.com
#
##############################################################################

{
	'name': 'Hide Taxes From Invoice and Bill',
    'version' : "16.0.0.2",
    'summary': """Show Or Hide Taxes From Invoice, Bill and Lines and from Invoice Report.""",
    'description' : '''
            Show Or Hide Taxes From Invoice, Bill and Lines and from Invoice Report.
    ''',
	'author': 'ShinefyTech',
	'maintainer': 'ShinefyTech',
	'depends': ['account'],
	'data': [	
		'views/res_config_view.xml',
		'views/invoice_view.xml'
	],
	'license': 'LGPL-3',
    'live_test_url':'https://youtu.be/kxNKh78Pw20',
    'installable': True,
    'auto_install': False,
	"images":['static/description/Banner.gif'],
    'price': '10',
    'currency': "USD",
}
