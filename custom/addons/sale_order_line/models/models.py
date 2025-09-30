from odoo import api, fields, models, _
from odoo.tools import float_is_zero, float_compare, float_round


class SaleOrderCustom(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        res = super(SaleOrderCustom, self).action_confirm()
        for order in self:
            for line in order.order_line:
                stock_moves = self.env['stock.move'].search([('sale_line_id', '=', line.id)])
                for move in stock_moves:
                    move.update({
                        'product_uom_qty': line.len_qty
                    })
        return res


class SaleOrderLineF(models.Model):
    _inherit = 'sale.order.line'
    _description = 'SaleOrderLineF'

    length = fields.Float(string='Length', default=1.0)
    len_qty = fields.Float(string="Quantity")

    product_uom_qty = fields.Float(
        string="Quantity",
        compute='_compute_product_uom_qty',
        digits='Product Unit of Measure', default=1.0,
        store=True, readonly=False, required=True, precompute=True)

    @api.depends('length', 'len_qty')
    def _compute_product_uom_qty(self):
        for line in self:
            line.product_uom_qty = line.length * line.len_qty

    # @api.depends('product_uom_qty', 'length')
    # def _compute_len_qty(self):
    #     """Compute len_qty as product_uom_qty * length"""
    #     for line in self:
    #         line.len_qty = line.product_uom_qty * line.length if line.product_uom_qty and line.length else 0.0
    #
    # @api.depends('price_unit', 'len_qty')
    # def _compute_amount(self):
    #     """Override the default _compute_amount to set price_subtotal as price_unit * len_qty"""
    #     for line in self:
    #         line.price_subtotal = line.price_unit * line.len_qty

    def _prepare_invoice_line(self, **optional_values):
        return super(SaleOrderLineF, self)._prepare_invoice_line(length=self.length, len_acc_qty=self.len_qty,
                                                                 quantity=self.product_uom_qty)


class InvoiceLine(models.Model):
    _inherit = 'account.move.line'

    length = fields.Float(string='Length', default=1.0)
    len_acc_qty = fields.Float(string="Quantity")

    quantity = fields.Float(
        string='Quantity',
        compute='_compute_quantity', store=True, readonly=False, precompute=True,
        digits='Product Unit of Measure',
        help="The optional quantity expressed by this line, e.g., number of products sold."
    )

    @api.depends('length', 'len_acc_qty', 'display_type')
    def _compute_quantity(self):
        for line in self:
            if line.display_type == 'product':
                line.quantity = line.length * line.len_acc_qty
            else:
                line.quantity = 0.0

    # @api.depends('length', 'quantity')
    # def _compute_len_qty(self):
    #     for line in self:
    #         line.len_acc_qty = line.length * line.quantity

    # @api.depends('len_acc_qty', 'price_unit', 'discount', 'tax_ids')
    # def _compute_totals(self):
    #     for line in self:
    #         subtotal = line.len_acc_qty * line.price_unit * (1 - (line.discount / 100.0))
    #         line.price_subtotal = subtotal
    #
    #         # Compute taxes correctly
    #         taxes = line.tax_ids.compute_all(subtotal, line.move_id.currency_id, 1.0, line.product_id,
    #                                          line.move_id.partner_id)
    #         line.price_total = taxes['total_included']  # This includes tax



# class AccountMove(models.Model):
#     _inherit = 'account.move'
#
#     total = fields.Float(string="Untaxed Amount", compute="_compute_total", store=True)
#     tax = fields.Float(string="Tax 15%", compute="_compute_total", store=True)
#     price_total = fields.Float(string="Total", compute="_compute_total", store=True)
#     amount_residual = fields.Monetary(string='Amount Due', compute='_compute_amount_due', store=True)
#     amount_tax = fields.Monetary(
#         string='Tax',
#         compute='_compute_amount', store=True, readonly=True,
#     )
#
#     @api.depends('invoice_line_ids.price_subtotal', 'invoice_line_ids.price_total', 'invoice_line_ids.tax_ids')
#     def _compute_total(self):
#         for move in self:
#             subtotal = sum(move.invoice_line_ids.mapped('price_subtotal'))
#             total_with_tax = sum(move.invoice_line_ids.mapped('price_total'))
#             total_tax = sum(line.price_total - line.price_subtotal for line in move.invoice_line_ids)
#             move.total = subtotal
#             move.price_total = total_with_tax
#             move.tax = total_tax
#             move.amount_tax = total_tax
#             print("*************", move.amount_tax)
#
#
#     @api.depends('price_total', 'payment_ids.amount')
#     def _compute_amount_due(self):
#         for move in self:
#             total_paid = sum(move.payment_ids.mapped('amount'))
#             move.amount_residual = move.price_total - total_paid  # Remaining due amount
#
#     def action_post(self):
#         moves_with_payments = self.filtered('payment_id')
#         other_moves = self - moves_with_payments
#         if moves_with_payments:
#             moves_with_payments.payment_id.action_post()
#         if other_moves:
#             other_moves._post(soft=False)
#
#         # Ensure amount_residual is set to price_total on posting
#         for move in self:
#             move.amount_residual = move.price_total
#
#         return True
#
#     def action_register_payment(self):
#         ''' Open the account.payment.register wizard to pay the selected journal entries.
#         :return: An action opening the account.payment.register wizard.
#         '''
#         return {
#             'name': _('Register Payment'),
#             'res_model': 'account.payment.register',
#             'view_mode': 'form',
#             'context': {
#                 'active_model': 'account.move',
#                 'active_ids': self.ids,
#                 'default_amount': self.price_total,  # Set price_total as default amount
#             },
#             'target': 'new',
#             'type': 'ir.actions.act_window',
#         }


# class AccountMove(models.Model):
#     _inherit = 'account.move'
#
#     total = fields.Float(string="Total", compute="_compute_total", store=True)
#     price_total = fields.Float(string="Total")
#
#     @api.depends('invoice_line_ids.price_subtotal', 'amount_tax')
#     def _compute_total(self):
#         for move in self:
#             move.total = sum(move.invoice_line_ids.mapped('price_subtotal')) + move.amount_tax
#             print("######## Total (Including Tax):", move.total)


