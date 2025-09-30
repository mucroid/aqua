# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class medical_insurance(models.Model):
    _name = 'medical.insurance'
    _rec_name = 'insurance_compnay_id'
    _description = "Medical Insurance"

    number = fields.Char('Number')
    medical_insurance_partner_id = fields.Many2one('res.partner', ' Owner', required=True)
    patient_id = fields.Many2one('res.partner', '   Owner')
    type = fields.Char('Insurance Type')
    member_since = fields.Date('Member Since')
    insurance_compnay_id = fields.Many2one('res.partner',
                                           string='Insurance Compnay')
    category = fields.Char('Category')
    notes = fields.Text('Extra Info')
    member_exp = fields.Date('Expiration Date')
    medical_insurance_plan_id = fields.Many2one('medical.insurance.plan', 'Plan')
    is_file_needed = fields.Boolean('Hospital File')
    is_pf_file = fields.Boolean('PF File  ')
    is_pay_slip = fields.Boolean('Pay Slip')
    is_bank_statement = fields.Boolean('Bank Statement')
    is_medical_bill = fields.Boolean('Medical Bill')

    @api.constrains('member_since', 'appointment_end')
    def check_dates(self):
        for rec in self:
            if rec.member_since > rec.member_exp:
                raise ValidationError(_('Insurance \nExpiration date must be greater than Member Since date'))
