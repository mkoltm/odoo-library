from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import ValidationError

LOAN_DAYS = 14
FINE_PER_DAY = 5.0


class Loan(models.Model):
    _name = "library.loan"
    _description = "Видача"

    copy_id = fields.Many2one("library.copy", required=True, ondelete="restrict")
    member_id = fields.Many2one("library.member", required=True, ondelete="restrict")
    book_author = fields.Char(related="copy_id.book_id.author")
    loan_date = fields.Date(default=fields.Date.context_today, required=True)
    due_date = fields.Date(compute="_compute_due_date", store=True)
    return_date = fields.Date()
    state = fields.Selection([("active", "Активна"), ("returned", "Повернена")], default="active")
    fine_amount = fields.Float(compute="_compute_fine_amount", store=True)
    is_overdue = fields.Boolean(compute="_compute_is_overdue")

    @api.depends("loan_date")
    def _compute_due_date(self):
        for rec in self:
            rec.due_date = rec.loan_date and rec.loan_date + timedelta(days=LOAN_DAYS)

    @api.depends("due_date", "return_date")
    def _compute_fine_amount(self):
        for rec in self:
            late = rec.return_date and rec.due_date and rec.return_date > rec.due_date
            rec.fine_amount = (rec.return_date - rec.due_date).days * FINE_PER_DAY if late else 0.0

    @api.depends("state", "due_date")
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for rec in self:
            rec.is_overdue = bool(rec.state == "active" and rec.due_date and rec.due_date < today)

    def _other_active_loans(self, current_id):
        return self.search_count([("copy_id", "=", self.copy_id.id), ("state", "=", "active"), ("id", "!=", current_id)])

    @api.onchange("copy_id")
    def _onchange_copy_id(self):
        if self.copy_id and self._other_active_loans(self._origin.id):
            return {"warning": {"title": "Примірник зайнятий", "message": "Цей примірник уже має активну видачу."}}

    @api.constrains("copy_id", "state")
    def _check_single_active(self):
        for rec in self:
            if rec.state == "active" and rec._other_active_loans(rec.id):
                raise ValidationError("Примірник уже має активну видачу.")

    @api.constrains("loan_date", "due_date")
    def _check_due_date(self):
        for rec in self:
            if rec.due_date and rec.due_date <= rec.loan_date:
                raise ValidationError("Термін повернення має бути пізніше дати видачі.")

    @api.constrains("loan_date", "return_date")
    def _check_return_date(self):
        for rec in self:
            if rec.return_date and rec.return_date < rec.loan_date:
                raise ValidationError("Дата повернення не може бути раніше дати видачі.")
