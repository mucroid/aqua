# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import fields, models

class AccountInvoice(models.Model):
    _inherit = "account.move"

    invoices_replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_invoices", string="Remove Taxes Invoices/Bills")


class AccountInvoiceLine(models.Model):
    _inherit = "account.move.line"

    invoices_replace_taxes = fields.Boolean(
        related="company_id.replace_taxes_invoices", string="Remove Taxes Invoices/Bills")
