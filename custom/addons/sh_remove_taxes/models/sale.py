# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import fields, models

class SaleOrder(models.Model):
    _inherit = "sale.order"

    replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_sales", string="Remove Taxes")


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_sales", string="Remove Taxes")
