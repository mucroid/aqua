# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import fields, models

class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_purchase", string="Remove Taxes")


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_purchase", string="Remove Taxes")
