# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api, _


class medical_speciality(models.Model):
    _name = "medical.speciality"
    _description = "Medical Speciality"
    _rec_name = 'medical_speciality'

    description = fields.Char('Description')
    medical_speciality = fields.Char('Medical Speciality', required=True)
