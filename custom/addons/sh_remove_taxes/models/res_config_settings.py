# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    replace_taxes_sales = fields.Boolean(
        related="company_id.replace_taxes_sales",
        readonly=False, string="Remove Taxes From Sales Order?")
    replace_taxes_purchase = fields.Boolean(
        related="company_id.replace_taxes_purchase",
        readonly=False, string="Remove Taxes From Purchase Order?")
    replace_taxes_invoices = fields.Boolean(
        related="company_id.replace_taxes_invoices",
        readonly=False, string="Remove Taxes From Customer Invoice & Vendor Bills?")

class AccountInvoice(models.Model):
    _inherit = "account.move"

    invoices_replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_invoices", string="Remove Taxes Invoices/Bills")


class AccountInvoiceLine(models.Model):
    _inherit = "account.move.line"

    invoices_replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_invoices", string="Remove Taxes Invoices/Bills")
