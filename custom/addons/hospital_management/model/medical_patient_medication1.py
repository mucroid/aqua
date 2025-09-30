# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _


class medical_patient_medication(models.Model):
    _name = 'medical.patient.medication'
    _rec_name = 'medical_medicament_id'
    _description = "Medical Patient Medication"

    medical_medicament_id = fields.Many2one('medical.medicament', string='Medicament', required=True)
    medical_patient_medication_id = fields.Many2one('medical.patient', string='Medication')
    is_active = fields.Boolean(string='Active', default=True)
    new_born_id = fields.Many2one('medical.newborn', 'New Born')
    start_treatment = fields.Datetime(string='Start Of Treatment', required=True)
    course_completed = fields.Boolean(string="Course Completed")
    doctor_physician_id = fields.Many2one('medical.physician', string='Physician')
    indication_pathology_id = fields.Many2one('medical.pathology', string='Indication')
    end_treatment = fields.Datetime(string='End Of Treatment', required=True)
    discontinued = fields.Boolean(string='Discontinued')
    dose = fields.Float(string='Dose')
    qty = fields.Integer(string='X')
    dose_unit_id = fields.Many2one('medical.dose.unit', string='Dose Unit')
    duration = fields.Integer(string="Treatment Duration")
    duration_period = fields.Selection([('minutes', 'Minutes'),
                                        ('hours', 'hours'),
                                        ('days', 'Days'),
                                        ('months', 'Months'),
                                        ('years', 'Years'),
                                        ('indefine', 'Indefine')], string='Treatment Period')
    medication_dosage_id = fields.Many2one('medical.medication.dosage', '    Frequency')

    frequency = fields.Integer(string='Frequency ')
    frequency_unit1 = fields.Selection([('seconds', 'Seconds'),
                                        ('minutes', 'Minutes'),
                                        ('hours', 'hours'),
                                        ('days', 'Days'),
                                        ('weeks', 'Weeks'),
                                        ('wr', 'When Required')], string='Unit')
    frequency_unit2 = fields.Selection([('seconds', 'Seconds'),
                                        ('minutes', 'Minutes'),
                                        ('hours', 'hours'),
                                        ('days', 'Days'),
                                        ('weeks', 'Weeks'),
                                        ('wr', 'When Required')], string='Unit  ')
    notes = fields.Text(string='Notes')

# vim=expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
