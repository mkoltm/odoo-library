from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


LOAN_DAYS = 14
FINE_PER_DAY = 5.0


class Loan(models.Model):
    _name = "library.loan"
    _description = "Видача"
    copy_id = fields.Many2one("library.copy", required=True, ondelete="restrict")
    member_id = fields.Many2one("library.member", required=True, ondelete="restrict")
    book_author = fields.Char(related="copy_id.book_id.author")
    loan_date = fields.Date(required=True, default=fields.Date.context_today)
    due_date = fields.Date(
        required=True,
        compute="_compute_due_date",
        store=True,
        readonly=True,
    )
    return_date = fields.Date()
    state = fields.Selection([("active", "Активна"), ("returned", "Повернена")], default="active")
    fine_amount = fields.Float(compute="_compute_fine_amount", store=True)
    is_overdue = fields.Boolean(compute="_compute_is_overdue")

    @api.depends("loan_date")
    def _compute_due_date(self):
        for rec in self:
            rec.due_date = (
                rec.loan_date + timedelta(days=LOAN_DAYS)
                if rec.loan_date
                else False
            )

    @api.depends("due_date", "return_date")
    def _compute_fine_amount(self):
        for rec in self:
            if rec.due_date and rec.return_date and rec.return_date > rec.due_date:
                overdue_days = (rec.return_date - rec.due_date).days
                rec.fine_amount = overdue_days * FINE_PER_DAY
            else:
                rec.fine_amount = 0.0

    @api.depends("state", "due_date")
    def _compute_is_overdue(self):
        for rec in self:
            today = fields.Date.context_today(rec)
            rec.is_overdue = bool(
                rec.state == "active" and rec.due_date and rec.due_date < today
            )

    @api.onchange("copy_id")
    def _onchange_copy_id(self):
        for rec in self:
            if not rec.copy_id:
                continue
            duplicate = self.search_count(
                [
                    ("copy_id", "=", rec.copy_id.id),
                    ("state", "=", "active"),
                    ("id", "!=", rec._origin.id),
                ]
            )
            if duplicate:
                return {
                    "warning": {
                        "title": _("Примірник уже виданий"),
                        "message": _("Для цього примірника вже є активна видача."),
                    }
                }

    @api.constrains("copy_id", "state")
    def _check_single_active_loan_per_copy(self):
        for rec in self:
            if rec.state != "active" or not rec.copy_id:
                continue
            duplicate = self.search(
                [
                    ("copy_id", "=", rec.copy_id.id),
                    ("state", "=", "active"),
                    ("id", "!=", rec.id),
                ],
                limit=1,
            )
            if duplicate:
                raise ValidationError(
                    _("Для одного примірника не може бути двох активних видач.")
                )

    @api.constrains("loan_date", "due_date")
    def _check_due_date_after_loan_date(self):
        for rec in self:
            if rec.loan_date and rec.due_date and rec.due_date <= rec.loan_date:
                raise ValidationError(_("Дата повернення має бути пізніше дати видачі."))

    @api.constrains("loan_date", "return_date")
    def _check_return_date_after_loan_date(self):
        for rec in self:
            if rec.loan_date and rec.return_date and rec.return_date < rec.loan_date:
                raise ValidationError(
                    _("Дата фактичного повернення не може бути раніше дати видачі.")
                )
