from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Enrollment(models.Model):
    _name = 'training.enrollment'
    _description = 'Training Center Enrollment'
    _order = 'enrollment_date desc'

    student_id = fields.Many2one(
        'training.student', 
        string='Student', 
        required=True, 
        ondelete='cascade'
    )
    session_id = fields.Many2one(
        'training.session', 
        string='Session', 
        required=True, 
        ondelete='cascade'
    )
    course_id = fields.Many2one(
        'training.course', 
        string='Course', 
        related='session_id.course_id', 
        store=True, 
        readonly=True
    )
    enrollment_date = fields.Date(
        string='Enrollment Date', 
        default=fields.Date.today, 
        required=True
    )
    status = fields.Selection([
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='active', required=True)

    # Helper field: IDs of students already enrolled in this session
    enrolled_student_ids = fields.Many2many(
        'training.student',
        compute='_compute_enrolled_student_ids',
        string='Already Enrolled Students'
    )

    @api.depends('session_id', 'session_id.enrollment_ids.student_id')
    def _compute_enrolled_student_ids(self):
        for record in self:
            if record.session_id:
                existing = record.session_id.enrollment_ids.filtered(
                    lambda e: e.id != record.id and e.status != 'cancelled'
                )
                record.enrolled_student_ids = existing.mapped('student_id')
            else:
                record.enrolled_student_ids = False

    @api.constrains('student_id', 'session_id')
    def _check_unique_student_session(self):
        for record in self:
            if not record.student_id or not record.session_id:
                continue
            domain = [
                ('student_id', '=', record.student_id.id),
                ('session_id', '=', record.session_id.id),
            ]
            if record.id:
                domain.append(('id', '!=', record.id))
            if self.search_count(domain) > 0:
                raise ValidationError(
                    f"Student '{record.student_id.name}' is already enrolled in session '{record.session_id.name}'."
                )