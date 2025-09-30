# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class medical_icu_ventilation(models.Model):
    _name = 'medical.icu.ventilation'
    _rec_name = 'medical_inpatient_icu_id'
    _description = "Medical ICU Ventilation"

    current_mv = fields.Boolean(string="Current", required=True, default=True)
    mv_start = fields.Datetime(string="From", required=True)
    mv_end = fields.Datetime(string="To", required=True)
    mv_period = fields.Char(string="Duration(Hours)", size=128, required=True)
    ventilation = fields.Selection(
        [('none', 'None - Maintains Own'), ('nppv', 'Non-Invasive Psitive Pressure'), ('ett', 'ETT'),
         ('tracheostomy', 'Tracheostomy')], string="Type")
    remarks = fields.Char(string="Remarks")
    medical_inpatient_icu_id = fields.Many2one('medical.inpatient.icu', string="Inpatient ICU")

    @api.constrains('mv_start', 'mv_end')
    def check_dates(self):
        for rec in self:
            if rec.mv_start > rec.mv_end:
                raise ValidationError(_('ICU Ventilation \nTo date must be grater then From Date'))

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:s
