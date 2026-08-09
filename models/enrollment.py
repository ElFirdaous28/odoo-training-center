from odoo import models, fields
from odoo.exceptions import ValidationError


class Enrollment(models.Model):
    _name = 'training.enrollment'
    _description = 'Training Center Enrollment'
    _order = 'enrollment_date desc'

    student_id = fields.Many2one(
        'training.student',
        string='Student',
        required=True
    )

    course_id = fields.Many2one(
        'training.course',
        string='Course',
        required=True
    )

    enrollment_date = fields.Date(
        string='Enrollment Date',
        default=fields.Date.today,
        required=True
    )

    status = fields.Selection(
        [
            ('active', 'Active'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='active',
        required=True
    )

    _sql_constraints = [
        (
            'unique_student_course',
            'unique(student_id, course_id)',
            'This student is already enrolled in this course.'
        ),
    ]