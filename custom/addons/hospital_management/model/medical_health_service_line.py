# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class medical_health_service_line(models.Model):
    _name = "medical.health_service.line"
    _rec_name = 'health_service_id'
    _description = "Medical Health Service Line"

    health_service_id = fields.Many2one('medical.health_service')
    to_invoice = fields.Boolean('Invoice', default=True)
    description = fields.Char('Description')
    product_id = fields.Many2one('product.product', 'Product')
    qty = fields.Integer('Qty')
    from_date = fields.Date('From')
    to_date = fields.Date('To')

    @api.constrains('from_date', 'to_date', )
    def _check_session_end(self):
        for rec in self:
            if rec.to_date <= rec.from_date:
                raise ValidationError(_('To Date must be greater than From Date!'))

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
