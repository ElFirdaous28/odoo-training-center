from odoo import models, fields

class Student(models.Model):
    _name = 'training.student'
    _description = 'Training Center Student'
    _order = 'name'

    name = fields.Char(string='Full Name', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    birth_date = fields.Date(string='Date of Birth')
    enrollment_ids = fields.One2many('training.enrollment', 'student_id', string='Enrollments')
    active = fields.Boolean(string='Active', default=True)