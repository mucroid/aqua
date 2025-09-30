# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    replace_taxes_sales = fields.Boolean("Remove Taxes From Sales Order ?")
    replace_taxes_purchase = fields.Boolean(
        "Remove Taxes From Purchase Order?")
    replace_taxes_invoices = fields.Boolean(
        "Remove Taxes from Customer Invoice & Vendor Bills?")
