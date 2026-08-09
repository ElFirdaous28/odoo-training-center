from odoo import models, fields


class Trainer(models.Model):
    _name = 'training.trainer'
    _description = 'Training Center Trainer'
    _order = 'name'

    name = fields.Char(
        string='Full Name',
        required=True
    )

    email = fields.Char(
        string='Email'
    )

    phone = fields.Char(
        string='Phone'
    )

    specialization = fields.Char(
        string='Specialization'
    )

    active = fields.Boolean(
        string='Active',
        default=True
    )