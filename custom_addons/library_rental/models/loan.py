from odoo import fields, models


class Loan(models.Model):
    _name = "library.loan"
    _description = "Видача"
    copy_id = fields.Many2one("library.copy", required=True, ondelete="restrict")
    member_id = fields.Many2one("library.member", required=True, ondelete="restrict")
    book_author = fields.Char(related="copy_id.book_id.author")
    loan_date = fields.Date(default=fields.Date.context_today)
    due_date = fields.Date()
    return_date = fields.Date()
    state = fields.Selection([("active", "Активна"), ("returned", "Повернена")], default="active")
