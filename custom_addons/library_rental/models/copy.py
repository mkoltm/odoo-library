from odoo import fields, models


class Copy(models.Model):
    _name = "library.copy"
    _description = "Примірник"
    _rec_name = "inventory_number"
    book_id = fields.Many2one("library.book", required=True, ondelete="restrict")
    inventory_number = fields.Char(required=True)
    condition = fields.Selection([("new", "Новий"), ("good", "Добрий"), ("damaged", "Пошкоджений")], default="new")
    loan_ids = fields.One2many("library.loan", "copy_id")
    _number_unique = models.Constraint("UNIQUE(inventory_number)", "Номер має бути унікальним.")
