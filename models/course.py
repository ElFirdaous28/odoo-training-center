from odoo import models, fields


class Course(models.Model):
    _name = 'training.course'
    _description = 'Training Center Course'
    _order = 'name'

    name = fields.Char(
        string='Course Name',
        required=True
    )

    description = fields.Text(
        string='Description'
    )

    duration = fields.Integer(
        string='Duration (Hours)'
    )

    trainer_id = fields.Many2one(
        'training.trainer',
        string='Trainer'
    )

    active = fields.Boolean(
        string='Active',
        default=True
    )