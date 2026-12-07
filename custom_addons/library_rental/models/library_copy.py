from odoo import fields, models


class LibraryCopy(models.Model):
    _name = "library.copy"
    _description = "Library Copy"
    _rec_name = "inventory_number"

    book_id = fields.Many2one("library.book", required=True, ondelete="restrict")
    inventory_number = fields.Char(required=True)
    condition = fields.Selection(
        [("new", "New"), ("good", "Good"), ("damaged", "Damaged")],
        default="new",
    )
    loan_ids = fields.One2many("library.loan", "copy_id")

    _unique_inventory_number = models.Constraint(
        "UNIQUE(inventory_number)",
        "Inventory number must be unique.",
    )
