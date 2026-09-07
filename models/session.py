from odoo import models, fields, api
from odoo.exceptions import ValidationError


class TrainingSession(models.Model):
    _name = 'training.session'
    _description = 'Training Session'
    _order = 'start_datetime desc'

    name = fields.Char(string='Session Title', required=True)
    course_id = fields.Many2one('training.course', string='Course', required=True, ondelete='cascade')
    trainer_id = fields.Many2one('training.trainer', string='Trainer')

    start_datetime = fields.Datetime(string='Start Time', default=fields.Datetime.now, required=True)
    end_datetime = fields.Datetime(string='End Time', required=True)
    duration = fields.Float(string='Duration (Hours)', compute='_compute_duration', store=True)

    seats = fields.Integer(string='Total Seats', default=10)
    enrollment_ids = fields.One2many('training.enrollment', 'session_id', string='Enrollments')
    taken_seats = fields.Float(string='Occupied Seats (%)', compute='_compute_taken_seats')

    @api.depends('start_datetime', 'end_datetime')
    def _compute_duration(self):
        for record in self:
            if record.start_datetime and record.end_datetime:
                diff = (record.end_datetime - record.start_datetime).total_seconds() / 3600.0
                record.duration = max(round(diff, 2), 0.0)
            else:
                record.duration = 0.0

    @api.constrains('start_datetime', 'end_datetime')
    def _check_dates(self):
        for record in self:
            if record.start_datetime and record.end_datetime and record.end_datetime < record.start_datetime:
                raise ValidationError("The session end time cannot be earlier than the start time.")

    @api.depends('seats', 'enrollment_ids')
    def _compute_taken_seats(self):
        for record in self:
            if not record.seats:
                record.taken_seats = 0.0
            else:
                active_count = len(record.enrollment_ids.filtered(lambda e: e.status != 'cancelled'))
                record.taken_seats = 100.0 * (active_count / record.seats)