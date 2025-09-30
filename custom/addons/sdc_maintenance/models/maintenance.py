# -*- coding: utf-8 -*-
from odoo import api, fields, models, SUPERUSER_ID, _, exceptions
import datetime as dt
from datetime import datetime


AVAILABLE_PRIORITIES = [
    ('0', 'Very low'),
    ('1', 'Low'),
    ('2', 'Normal'),
    ('3', 'High')
]


class MaintenanceZone(models.Model):
    _name = 'maintenance.zone'
    _description = 'maintenance zone'
    _order = 'name asc'
    
    name = fields.Char('Zone', required=True)
    code = fields.Char('Reference')
    manager_id = fields.Many2one('res.users', 'Responsible')
    description = fields.Text('Description')
   
    
class ProductPiece(models.Model):
    _name = 'product.piece'
    _description = 'piece de rechane'

    product_id = fields.Many2one('product.product', u'Spare part',
                                 domain=[('is_piece', '=', True)])
    ref_intern = fields.Char('Reference')
    qte = fields.Integer('Quantity')
    type_id = fields.Many2one('maintenance.piece', 'Type')
    piece_id_equi = fields.Many2one('maintenance.equipment', u'Equipment')
    piece_id_intrv = fields.Many2one('maintenance.intervention', u'Intervention')
    piece_id_incid = fields.Many2one('maintenance.order', u'Work Order')
    available = fields.Boolean('Available', readonly=True)

    @api.onchange('product_id')
    def onchange_product(self):
        if self.product_id:
            product_obj = self.env['product.product'].browse(self.product_id.id)
            self.ref_intern = product_obj.default_code or False


class MaintenancePiece(models.Model):
    _name = "maintenance.piece"
    _description = "maintenance piece"
    _order = 'name asc'

    name = fields.Char('Name', required=True)
    code = fields.Char('Code')
    description = fields.Text('Description')


class MaintenanceCritical(models.Model):
    _name = "maintenance.critical"
    _description = "critical"
    _order = 'name asc'

    name = fields.Char('Name', required=True)
    code = fields.Char('Code')
    description = fields.Text('Description')


class ResPartner(models.Model):
    _inherit = "res.partner"

    customer = fields.Boolean(string="Customer")
    supplier = fields.Boolean(string="Supplier")


class MaintenanceEquipement(models.Model):
    _inherit = 'maintenance.equipment'

    @api.depends('intervention_ids')
    def _intervention_count(self):
        for rec in self:
            rec.intervention_count = len(rec.intervention_ids)

    @api.depends('ot_ids')
    def _wo_count(self):
        for rec in self:
            rec.ot_count = len(rec.ot_ids)

    @api.depends('maintenance_ids')
    def _pm_count(self):
        for rec in self:
            rec.pm_count = len(rec.maintenance_ids.filtered(lambda x: x.maintenance_type == 'preventive'))

    @api.depends('maintenance_ids')
    def _cm_count(self):
        for rec in self:
            rec.cm_count = len(rec.maintenance_ids.filtered(lambda x: x.maintenance_type == 'corrective'))

    def _days_waranty(self):
        for record in self:
            if record.deadlinegar:
                today = datetime.today().strftime('%Y-%m-%d')
                deadline = record.deadlinegar.strftime('%Y-%m-%d')
                if today < deadline:
                    record.warranty_func = False
                else:
                    record.warranty_func = True
            else:
                record.warranty_func = True
        return True

    trademark = fields.Char(u'Marque')
    technique_file = fields.Binary(u'Technical file')
    product_ids = fields.One2many('product.piece', 'piece_id_equi', u'Spare parts')
    startingdate = fields.Date(u"Start date")
    deadlinegar = fields.Date(u"End date")
    warranty_func = fields.Boolean(string='Under warranty', compute='_days_waranty')
    safety = fields.Text(u'Security instructions')
    image = fields.Binary(u'Image')
    intervention_ids = fields.One2many('maintenance.intervention', 'equipment_id', u'Intervention')
    ot_ids = fields.One2many('maintenance.order', 'equipment_id', u'Work order')
    intervention_count = fields.Integer(string='Intervention', compute='_intervention_count')
    ot_count = fields.Integer(compute='_wo_count',  string='WO')
    pm_count = fields.Integer(compute='_pm_count', string='PM')
    cm_count = fields.Integer(compute='_cm_count', string='CM')


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_piece = fields.Boolean(u'Spare part')

    
class MaintenanceIntervention(models.Model):
    _name = "maintenance.intervention"
    _description = "Intervention request"
    _order = "name desc"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    def archive_equipment_request(self):
        self.write({'archive': True})

    def action_draft(self):
        self.state = 'draft'
        return True

    def action_cancel(self):
        self.state = 'cancel'
        return True

    def action_done(self):
        self.state = 'done'
        return True

    def action_process(self):
        self.state = 'process'
        return True       
        
    name = fields.Char('Number', readonly=True,
                     default=lambda x: x.env['ir.sequence'].get('maintenance.intervention'))
    zone_id = fields.Many2one('maintenance.zone', u'Zone')
    equipment_id = fields.Many2one('maintenance.equipment', u'Equipment')
    category_id = fields.Many2one('maintenance.equipment.category', related='equipment_id.category_id',
                                  string='Category', store=True, readonly=True)
    partner = fields.Many2one('res.partner', u'Customer', domain=[('customer', '=', True)])
    warranty = fields.Boolean(u'Under warranty')
    failure_type = fields.Many2one('maintenance.failure', u'Failure type')
    contact = fields.Char(u'Contact')
    date_inter = fields.Datetime(u'Start date')
    date_end = fields.Datetime(u'End date')
    date = fields.Datetime('Date', default=datetime.today())
    user_id = fields.Many2one('res.users', u'Responsible', track_visibility='always',
                            default=lambda self: self._uid)
    technician_id = fields.Many2one('res.users', u'Technician')
    priority = fields.Selection(AVAILABLE_PRIORITIES,
                                string='Priority')
    color = fields.Integer('Color Index')
    observation = fields.Text(u'Intervention report')
    bon_bool = fields.Boolean(u'Work order')
    motif = fields.Text('Motif')
    product_ids = fields.One2many('product.piece', 'piece_id_intrv', u'Spare part')
    type = fields.Many2one('intervention.type', string="Intervention type")
    state_machine = fields.Selection([('start', 'Start'), ('stop', 'Stop')], u'State on demand')
    state = fields.Selection([('draft', u'New request'), ('process', u'In process'), ('worko', u'Work order'),
                              ('done', u'Done'), ('cancel', u'Cancel')], u'Status', track_visibility='always', default='draft')
    kanban_state = fields.Selection([('normal', 'In Progress'), ('blocked', 'Blocked'), ('done', 'Ready for next stage')],
                                    string='Kanban State', required=True, default='normal', track_visibility='onchange')
    type_re = fields.Selection([('re', u'Claim'), ('inter', u'Intervention'), ('pm', u'Preventive Maintenance'),
                              ('cm', u'Maintenance corrective'), ('lot', u'Lot')], u'Resource type', default='inter')
    history_ids = fields.One2many('maintenance.history', 'intervention_id', u'Affected resources', ondelete='set null')
    reclamation = fields.Text('Claim Object ')
    sale_order_id = fields.Many2one('sale.order', u'Quotqtion')
    date_service = fields.Date(u'Start date')
    date_reception = fields.Date(u'Receive date')
    amount = fields.Float(u'Taux'),
    devis_ok = fields.Boolean(u'Invoiced'),
    ot = fields.Char(u'Work order Number', track_visibility='always')

    @api.onchange('equipment_id')
    def _equipement(self):
        equipement_id = self.env['maintenance.equipment'].browse(self.equipment_id.id)
        if equipement_id.warranty_func:
            self.warranty = True
        else:
            self.warranty = False

    @api.depends('bon_bool')
    def action_gererate_order(self):
        for object_inter in self:  
            if not object_inter.bon_bool:
                data = {
                          'name': object_inter.name or False,
                          'priority': object_inter.priority or False,
                          'reclamation': object_inter.motif or False,
                          'partner_id': object_inter.partner and object_inter.partner.id or False,
                          'zone_id': object_inter.zone_id and object_inter.zone_id.id or False,
                          'warranty': object_inter.warranty,
                          'interv_ok': True,
                          'type_id': object_inter.type.id or False,
                          'failure_type': object_inter.failure_type.id or False,
                          'technician_id': object_inter.technician_id.id or False,
                          'interv_id': object_inter.id or False,
                          'state_machine': object_inter.state_machine or False,
                          'user_id': object_inter.user_id.id or False,
                          'equipment_id': object_inter.equipment_id and object_inter.equipment_id.id or False,
                          }
                obj_gen = self.env['maintenance.order'].create(data)
                ot = self.env['maintenance.order'].browse(obj_gen.id)
                ote = ot.name or False
                self.write({'ot': ote})
                if object_inter.history_ids:
                    for object_line in object_inter.history_ids:
                        resources_line = {
                                          'incident_id': obj_gen.id,
                                          'name': object_line.name or False,
                                          'user_id': object_line.user_id and object_line.user_id.id or False,
                                          'date': object_line.date or False,
                                          'description': object_line.description or False,
                                          }
                        self.env['maintenance.history'].create(resources_line)
                                
                if object_inter.product_ids:
                    for r in object_inter.product_ids:
                        product_line = {
                                          'piece_id_incid': obj_gen.id,
                                          'product_id': r.product_id.id,
                                          'ref_intern': r.ref_intern or None,
                                          'qte': r.qte or None,
                                          'type_id': r.type_id and r.type_id.id or None,
                                          }
                        self.env['product.piece'].create(product_line)
                
                object_inter.bon_bool=True
            else:
                raise exceptions.except_orm(u'Hoops!! ', u'Work order is already generated!')
        return True

    def mail_notif(self):
        text_inter = u"""<div style="font-family: 'Lucica Grande', Ubuntu, Arial, Verdana, sans-serif; font-size: 12px; color: rgb(34, 34, 34); background-color: rgb(255, 255, 255); ">
                <p>Hello %s </p>
                <p>You are assigned to this intervention : %s</p>
                <br/>
                <p>-----------------------------</p>
                <p>Customer  : %s </p>
                 <p>Equipment  : %s </p>
                <p>Category  : %s </p>
                <p>Equipment state : %s </p>
                <p>Priority  : %s </p>
                <p>Date  : %s </p>
                <p>Responsible  : %s </p>
                <p>Motif  : %s </p>
                <p>------------------------------</p>
                <p>Maintenance service</p>
                </div>
                """
        mail_content = text_inter % (
                                    self.technician_id.name or False,
                                    self.name or False,
                                    self.partner.name or False,
                                    self.equipment_id.name or False,
                                    self.category_id.name or False,
                                    self.state_machine or False,
                                    self.priority or False,
                                    self.date_end or False,
                                    self.user_id.name or False,
                                    self.motif or False,
                                    )

        main_content = {
                        'subject': _('Maintenance service - Intervention N° : %s') % self.name,
                        'author_id': self.env.user.user_id.id,
                        'body_html': mail_content,
                        'email_to': self.technician_id.login,
                    }
        self.env['mail.mail'].create(main_content).send()

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.env['ir.sequence'].get('maintenance.intervention'),
            'bon_bool': False
        })
        return super(MaintenanceIntervention, self).copy(default)


    @api.depends('product_ids')
    def action_check_availability(self):
        if self.product_ids:
            for product in self.product_ids:
                available = product.product_id.qty_available
                if available > 0:
                    product.available = True
                else:
                    product.available = False
        else:
            raise exceptions.except_orm(u'Hoops!! ', u'No spare  parts to check!')


class MaintenanceFailure(models.Model):
    _name = "maintenance.failure"
    _description = "failure cause"
    _order = 'name asc'

    name = fields.Char('Type', required=True)
    code = fields.Char('Code')
    description = fields.Text('Description')


class MaintenanceHistory(models.Model):
    _name = "maintenance.history"
    _description = "order follow-up history"

    name = fields.Char(u'Object')
    hours = fields.Float(u'Duration')
    date = fields.Datetime(u'Date + Hour', default=datetime.today())
    description = fields.Text(u'Description')
    incident_id = fields.Many2one('maintenance.order', u'Word order')
    intervention_id = fields.Many2one('maintenance.intervention', u'Intervention')
    user_id = fields.Many2one('res.users', u'Member', default=lambda self: self._uid)


class MaintenanceOrder(models.Model):
    _name = "maintenance.order"
    _description = "Order" 
    _order = "name desc"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    def action_print(self):
        return self.env.ref('sdc_maintenance.report_maintenance_incident').report_action(self)

    @api.depends('interv_id')
    def action_done(self):
        if self.interv_id:
            objet_inter = self.env['maintenance.intervention'].browse(self.interv_id.id)
            report=self.description
            objet_inter.write({'state': 'done', 'observation': report})
            return self.write({'state': 'done'})

    def action_draft(self):
        self.state = 'plan'
        return True

    def action_process(self):
        self.state = 'draft'
        return True

    def action_cancel(self):
        self.state = 'cancel'
        return True       

    @api.depends('interv_id')
    def action_devis(self):
        if self.interv_id:
            objet_inter = self.env['maintenance.intervention'].browse(self.interv_id.id)
            report = self.description
            objet_inter.write({'state': 'done', 'observation': report})
            return self.write({'state': 'invoice'})
        else:
            return self.write({'state': 'invoice'})
    
    name = fields.Char(u'Number', readonly=True,
                       default=lambda x: x.env['ir.sequence'].get('maintenance.order'))
    state = fields.Selection([('plan', u'Planned'), ('draft', u'Draft'), ('invoice', u'Quotation'),
                              ('done', u'Done'), ('cancel', u'Cancel')], u'Status', track_visibility='always', default = 'plan')
    zone_id = fields.Many2one('maintenance.zone', u'Zone')
    partner_id = fields.Many2one('res.partner', u'Customer', domain=[('customer', '=', True)])
    equipment_id = fields.Many2one('maintenance.equipment', u'Equipment')
    category_id = fields.Many2one('maintenance.equipment.category', related='equipment_id.category_id',
                                  string='Category', store=True, readonly=True)
    warranty = fields.Boolean(u'Under warranty')
    type_id = fields.Many2one('intervention.type', u'Intervention type')
    date = fields.Datetime(u'Date de l’OT', default=datetime.today())
    user_id = fields.Many2one('res.users', u'Responsible', track_visibility='always',
                              default=lambda self: self._uid)
    product_ids = fields.One2many('product.piece', 'piece_id_incid', u'Spare parts')
    history_ids = fields.One2many('maintenance.history', 'incident_id', u'Affected resources',
                                  ondelete='set null')
    description = fields.Text(u'Report')
    reclamation = fields.Text(u'Description')
    devis_ok = fields.Boolean(u'Quotation')
    interv_id = fields.Many2one('maintenance.intervention', u'Source')
    cm_ok = fields.Boolean(u'cm ok')
    pm_ok = fields.Boolean(u'pm ok')
    interv_ok = fields.Boolean(u'interv ok')
    failure_type = fields.Many2one('maintenance.failure', u'Failure type')
    devis_track = fields.Char(u'Quotation number', track_visibility='always')
    maintenance_id = fields.Many2one('maintenance.checklist.history', 'Control list')
    state_machine = fields.Selection([('start', 'Start'), ('stop', 'Stop')], u'Equipment state')
    technician_id = fields.Many2one('res.users', u'Technician')
    priority = fields.Selection(AVAILABLE_PRIORITIES, string='Priority')
    color = fields.Integer('Color Index')
    kanban_state = fields.Selection([('normal', 'In Progress'), ('blocked', 'Blocked'), ('done', 'Ready for next stage')],
                                    string='Kanban State', required=True, default='normal', track_visibility='onchange')

    _sql_constraints = [
        ('maintenance_order_model_uniq', 'unique (name)', u'la Référence de l\'ordere de mission doit être unique'),
    ]

    def mail_notif(self):
        text_inter = u"""<div style="font-family: 'Lucica Grande', Ubuntu, Arial, Verdana, sans-serif; font-size: 12px; color: rgb(34, 34, 34); background-color: rgb(255, 255, 255); ">
                <p>Hello %s </p>
                <p>You are assigned to this work order: %s</p>
                <br/>
                <p>-----------------------------</p>
                <p>Customer  : %s </p>
                <p>Equipment  : %s </p>
                <p>Category  : %s </p>
                <p>Equipment state : %s </p>
                <p>Priority  : %s </p>
                <p>Date  : %s </p>
                <p>Responsible  : %s </p>
                <p>Motif  : %s </p>
                <p>------------------------------</p>
                <p> Maintenance service</p>
                </div>
                """
        mail_content = text_inter % (
                                    self.technician_id.name or None,
                                    self.name or None,
                                    self.partner_id.name or None,
                                    self.equipment_id.name or None,
                                    self.category_id.name or None,
                                    self.state_machine or None,
                                    self.priority or None,
                                    self.date or None,
                                    self.user_id.name or None,
                                    self.reclamation or None,
                                    )

        main_content = {
                        'subject': _('Maintenance service - Work order N° : %s') % self.name,
                        'author_id': self.env.user.user_id.id,
                        'body_html': mail_content,
                        'email_to': self.technician_id.login,
                    }
        self.env['mail.mail'].create(main_content).send()
            
    @api.onchange('equipment_id')
    def onchange_equipement(self):
        if self.equipment_id:
            object_patrimoin = self.env['maintenance.equipment'].browse(self.equipment_id.id)
            if object_patrimoin.warranty_func:
                self.warranty = True 
            else:
                self.warranty = False

    def copy(self, default=None):
        default = dict(default or {})
        default.update({
            'name': self.env['ir.sequence'].get('maintenance.order')})
        return super(MaintenanceOrder, self).copy(default)

    def action_gererate_invoice(self):
        for object_inter in self:  
                if object_inter.partner_id:    
                    sale_order_id = self.env['sale.order'].create({'origin': object_inter.name or None,
                                                                    'note': 'OT-' + object_inter.description or None,
                                                                    'partner_id': object_inter.partner_id and object_inter.partner_id.id or None,
                                                                    })
                    devis_obj = self.env['sale.order'].browse(sale_order_id.id)
                    devis = devis_obj.name or None
                    self.write({'devis_track': devis})
                    if object_inter.product_ids:
                        for object_line in object_inter.product_ids:
                            sale_order_line = {
                                                  'product_id': object_line.product_id.id or None,
                                                  'name': object_line.product_id.name or None,
                                                  'product_uom_qty': object_line.qte,
                                                  'order_id': sale_order_id.id,
                                                  }
                            self.env['sale.order.line'].create(sale_order_line)
                    """if sale_order_id:
                        product_id = self.env['product.product'].search([('product_tmpl_id', '=', object_inter.equipment_id.id)])
                        data = {
                                'product_id':product_id.id or None,
                                'order_id': sale_order_id.id,
                               }
                        self.env['sale.order.line'].create(data)"""
                        
                    object_inter.state = 'done'
                else:
                    raise exceptions.except_orm(u'Hoops!!!', u'Choose a customer!')
        return True

    @api.depends('product_ids')
    def action_check_availability(self):
        if self.product_ids:
            for product in self.product_ids:
                available = product.product_id.qty_available
                if available > 0:
                    product.available = True
                else:
                    product.available = False
        else:
            raise exceptions.except_orm(u'Hoops!!!', u'No spare part to check!')


class InterventionType(models.Model):
    _name = "intervention.type"
    _description = "intervention type"
    _order = 'name asc'
    
    name = fields.Char('Name', required=True)
    code = fields.Char('Code')
    description = fields.Text('Description')
    

class MaintenanceChecklistHistory(models.Model):
    _name = "maintenance.checklist.history"
    _description = "Checklist History"
    _inherit = ['mail.thread']
    _order = 'name desc'
    
    @api.onchange('checklist_id')
    def onchange_checklist_id(self):
        if self.checklist_id:
            question_ids = self.env['maintenance.question'].search([('checklist_id', '=', self.checklist_id.id)])
            for line in question_ids:
                data = {'name': line.name,
                        'checklist_history_id': self.id}
                self.env['maintenance.answer.history'].create(data)

    def action_done(self):
        self.state = 'done'
        return True

    def action_confirmed(self):
        self.state = 'confirmed'
        return True

    def action_draft(self):
        self.state = 'draft'
        return True

    name = fields.Char("Name", default=lambda x: x.env['ir.sequence'].get('maintenance.checklist.history'))
    zone_id = fields.Many2one('maintenance.zone', u'Zone')
    checklist_id = fields.Many2one('maintenance.checklist', 'Control list')
    answers_ids = fields.One2many("maintenance.answer.history", "checklist_history_id", "Answers")
    ot_ids = fields.One2many('maintenance.order', 'maintenance_id', "Work order")
    date_planned = fields.Datetime("Planned date")
    date_end = fields.Datetime("End date")
    category_id = fields.Many2one('maintenance.equipment.category', u'Category')
    user_id = fields.Many2one('res.users', 'Responsible', track_visibility='always')
    state = fields.Selection([('draft', 'Draft'), ('confirmed', 'Confirmed'), ('done', 'Done')],
                             "Status", track_visibility='always', default='draft')


class MaintenanceCheckList(models.Model):
    _name = "maintenance.checklist"
    _description = "checklist"
    _order = 'sequence, id'
    
    name = fields.Char("Name", required=True)
    active = fields.Boolean("Active", default=1)
    planned_date = fields.Float("Planned date")
    sequence = fields.Integer('Sequence')
    description = fields.Text('Description')
    questions_ids = fields.One2many("maintenance.question", "checklist_id", "Questions")
    equipment_type = fields.Many2one('maintenance.equipment.category', u'Category')


CHOICE_MAINT = [
    ('done', 'Done'),
    ('bon', 'Good'),
    ('worst', 'Worst'),
    ('inapplicable', 'Inapplicable')]


class MaintenanceQuestionHistory(models.Model):
    _name = "maintenance.answer.history"
    _description = "Answers"
    _order = 'sequence, id'
       
    name = fields.Char(u"Action to perform", required=True)
    sequence = fields.Integer('Sequence')
    checklist_history_id = fields.Many2one('maintenance.checklist.history', u'Control list')
    answer = fields.Selection(CHOICE_MAINT, u"State")
    detail = fields.Char(u"Detail")


class MaintenanceQuestion(models.Model):
    _name = "maintenance.question"
    _description = "Question"
    _order = 'sequence'
    
    name = fields.Char("Question", required=True)
    sequence = fields.Integer('Sequence')
    checklist_id = fields.Many2one('maintenance.checklist', 'Control list', required=True)


class MaintenanceRequest(models.Model):
    _inherit = 'maintenance.request'

    def _days_next_due(self):
        for record in self:
            if (record.meter == "days") and record.maintenance_type == "preventive" and record.days_last_done:
                interval = dt.timedelta(days=record.days_interval)
                last_done = record.days_last_done
                last_done = (datetime.strptime(str(last_done), '%Y-%m-%d') + interval)
                record.days_next_due = last_done
            else:
                record.days_next_due = None
        return True

    def _days_left(self):
        for record in self:
            if (record.meter == "days") and record.maintenance_type == "preventive" and record.days_last_done:
                interval = dt.timedelta(days=record.days_interval)
                last_done = record.days_last_done
                last_done = (datetime.strptime(str(last_done), '%Y-%m-%d') + interval)
                now = dt.datetime.now()
                due_days = last_done - now
                record.days_left = due_days.days
            else:
                record.days_left = None
        return True

    def _get_state(self):
        for record in self:
            if record.meter == u'days':
                if record.days_left <= 0:
                    record.state = u'Exceeded'
                elif record.days_left <= record.days_warn_period:
                    record.state = u'Approached'
                else:
                    record.state = u'OK'
        return True
          
    meter = fields.Selection([('days', 'Day')], u'Unit', default='days')
    recurrent = fields.Boolean(u'Recurrent ?', help="Mark this option if PM is periodic")
    days_interval = fields.Integer(u'Interval (days)')
    days_last_done = fields.Date(u'Last maintenance')
    days_next_due = fields.Date(compute='_days_next_due', string='Next maintenance')
    days_warn_period = fields.Integer('Alert date')
    days_left = fields.Integer(compute='_days_left', string='Remaining days')
    state = fields.Char(compute='_get_state', string='Status', track_visibility='always')
    motif = fields.Text('Motif')
    technician_user_id = fields.Many2one('res.users', string='Technician',
                                         track_visibility='onchange', oldname ='user_id')
    state_machine = fields.Selection([('start', 'Start'), ('stop', 'Stop')],
                                     u'State on demand', default='start')
    equipment_id = fields.Many2one('maintenance.equipment', u'Equipment')
    partner_id = fields.Many2one('res.partner', u'Customer', domain=[('customer', '=', True)])

    def mail_notif(self):
        text_inter = u"""<div style="font-family: 'Lucica Grande', Ubuntu, Arial, Verdana, sans-serif; font-size: 12px; color: rgb(34, 34, 34); background-color: rgb(255, 255, 255); ">
                <p>Hello %s </p>
                <p>You are assigned to this maintenance : %s</p>
                <br/>
                <p>-----------------------------</p>
                <p>Customer  : %s </p>
                <p>Equipment  : %s </p>
                <p>Category  : %s </p>
                <p>Equipment state  : %s </p>
                <p>Priority  : %s </p>
                <p>Date  : %s </p>
                <p>Responsible  : %s </p>
                <p>Motif  : %s </p>
                <p>------------------------------</p>
                <p>Maintenance service</p>
                </div>
                """
        mail_content = text_inter %(
                                    self.technician_user_id.name or False,
                                    self.name or False,
                                    self.partner_id.name or False,
                                    self.equipment_id.name or False,
                                    self.category_id.name or False,
                                    self.state_machine or False,
                                    self.priority or False,
                                    self.schedule_date or False,
                                    self.owner_user_id.name or False,
                                    self.motif or False,
                                    )

        main_content = {
                        'subject': _('Maintenance service - maintenance N° : %s') % self.name,
                        'author_id': self.env.user.user_id.id,
                        'body_html': mail_content,
                        'email_to': self.technician_user_id.login,
                    }
        self.env['mail.mail'].create(main_content).send()