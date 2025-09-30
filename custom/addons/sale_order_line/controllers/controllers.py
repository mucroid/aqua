# -*- coding: utf-8 -*-
# from odoo import http


# class ApsPurchaseOrderReport(http.Controller):
#     @http.route('/aps_purchase_order_report/aps_purchase_order_report', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/aps_purchase_order_report/aps_purchase_order_report/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('aps_purchase_order_report.listing', {
#             'root': '/aps_purchase_order_report/aps_purchase_order_report',
#             'objects': http.request.env['aps_purchase_order_report.aps_purchase_order_report'].search([]),
#         })

#     @http.route('/aps_purchase_order_report/aps_purchase_order_report/objects/<model("aps_purchase_order_report.aps_purchase_order_report"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('aps_purchase_order_report.object', {
#             'object': obj
#         })
