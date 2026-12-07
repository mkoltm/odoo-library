from odoo import fields, models


class LibraryMember(models.Model):
    _name = "library.member"
    _description = "Library Member"
    _inherits = {"res.partner": "partner_id"}

    partner_id = fields.Many2one("res.partner", required=True, ondelete="restrict")
    membership_number = fields.Char(required=True)
    loan_ids = fields.One2many("library.loan", "member_id")

    _unique_membership_number = models.Constraint(
        "UNIQUE(membership_number)",
        "Membership number must be unique.",
    )
