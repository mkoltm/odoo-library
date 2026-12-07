from odoo import fields, models


class Member(models.Model):
    _name = "library.member"
    _description = "Читач"
    _inherits = {"res.partner": "partner_id"}
    partner_id = fields.Many2one("res.partner", required=True, ondelete="restrict")
    membership_number = fields.Char(required=True)
    loan_ids = fields.One2many("library.loan", "member_id")
    _number_unique = models.Constraint("UNIQUE(membership_number)", "Номер має бути унікальним.")
