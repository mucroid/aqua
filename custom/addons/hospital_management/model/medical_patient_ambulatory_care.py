# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class medical_patient_ambulatory_care(models.Model):
    _name = 'medical.patient.ambulatory_care'
    _description = "Medical Patient Ambulatory Care"

    name = fields.Char(string='Name', required=True, size=256)
    ordering_physician_id = fields.Many2one('operating.physician', string='Operating Physician')
    session_number = fields.Integer(string='Session #', required=True)
    health_physician_id = fields.Many2one('health.professional', string='Health Professional')
    patient_id = fields.Many2one('medical.patient', string='Patient', required=True)
    medical_patient_evaluation_id = fields.Many2one('medical.patient.evaluation', string='Related Evaluation')
    session_start = fields.Datetime(string='Start', required=True)
    state = fields.Selection([('done', 'Done'),
                              ('draft', 'Draft')],
                             string='Status')
    procedures_ids = fields.One2many('medical.ambulatory_care_procedure',
                                     'medical_patient_ambulatory_care_procedure_id')
    session_notes = fields.Text(string='Session', required=True, default='Stable')
    warning = fields.Boolean(string='Warning')
    session_end = fields.Datetime(string="End", required=True)
    next_session = fields.Datetime(string='Next Session')
    temperature = fields.Float(string='Temperature')
    systolic = fields.Integer(string="Systolic Pressure")
    diastolic = fields.Integer(string='Diastolic Pressure')
    bpm = fields.Integer(string='Heart Rate')
    respiratory_rate = fields.Integer(string="Respiratory Rate")
    osat = fields.Integer(string="Oxygen Saturation")
    glycemia = fields.Integer(string="Glycemia")
    evolution = fields.Selection([('initial', 'Initial'),
                                  ('n', 'Status Quo'),
                                  ('i', 'Improving'),
                                  ('w', 'Worsening')],
                                 string="Evolution")
    stock_location_id = fields.Many2one('stock.location', string='Care Location')
    medicaments_ids = fields.One2many('medical.patient.ambulatory_care.medicament',
                                      'medical_patient_rounding_ambulatory_care_medicament_id', string='Medicaments')
    medical_supplies_ids = fields.One2many('medical.patient.ambulatory_care.medical_supply',
                                           'medical_patient_rounding_ambulatory_care_supply_id',
                                           string='Medical Supplier')
    vaccines_ids = fields.One2many('medical.patient.ambulatory_care.vaccine',
                                   'medical_patient_ambulatory_care_vaccine_id', string=' Vaccines')
    move_ids = fields.One2many('stock.move', 'medical_patient_rounding_move_id', string="Moves")

    @api.constrains('session_end', 'next_session', 'session_start')
    def _check_session_end(self):
        for rec in self:
            if rec.session_end <= rec.session_start:
                raise ValidationError(_('Patient Ambulatory Care \nSession End Date Not Less Than Session Start Date.'))
            if rec.next_session < rec.session_start:
                raise ValidationError("Patient Ambulatory Care \nNext Session must be greater than  Session Start Date")
            if rec.next_session < rec.session_end:
                raise ValidationError("Patient Ambulatory Care \nNext Session must be greater than  Session End Date!")
