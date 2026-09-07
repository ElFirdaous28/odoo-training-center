from odoo import models, fields, api

class Course(models.Model):
    _name = 'training.course'
    _description = 'Training Center Course'
    _order = 'name'

    name = fields.Char(string='Course Name', required=True)
    description = fields.Text(string='Description')
    duration = fields.Integer(string='Duration (Hours)')
    trainer_id = fields.Many2one('training.trainer', string='Default Trainer')
    session_ids = fields.One2many('training.session', 'course_id', string='Sessions')
    
    # Direct access to all enrollments across all sessions of this course
    enrollment_ids = fields.One2many(
        'training.enrollment', 
        'course_id', 
        string='Course Enrollments'
    )
    
    active = fields.Boolean(string='Active', default=True)