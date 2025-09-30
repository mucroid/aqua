# -*- coding: utf-8 -*-
##############################################################################
#
#    Shinefy Technologies Pvt. Ltd.
#    Copyright (C) 2022 Shinefy Technologies.
#    Author: Shinefy Technologies
#    
#    For Module Support : shinefytech@gmail.com  or Skype : shinefytech@gmail.com
#
##############################################################################

from odoo import api, fields, models, modules

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    hide_tax = fields.Boolean(string="Remove Taxes From Invoice and Bill?")
    
    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        res.update(
            hide_tax = self.env['ir.config_parameter'].sudo().get_param('disable_taxes_invoice_sf.hide_tax'),
        )
        return res

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        param = self.env['ir.config_parameter'].sudo()

        field1 = self.hide_tax and self.hide_tax or False
        inv_ids = self.env['account.move'].search([])
        
        if field1 == True:
            for inv in inv_ids:
                inv.is_hide_tax = True
        else:
            for inv in inv_ids:
                inv.is_hide_tax = False


        param.set_param('disable_taxes_invoice_sf.hide_tax', field1)

class AccountMove(models.Model):
    _inherit = 'account.move'

    is_hide_tax = fields.Boolean(string="Remove Taxes")