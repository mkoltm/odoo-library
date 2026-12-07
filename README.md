# Library Rental

Модуль Odoo 19 Community для курсу «ERP-CRM системи» (Трек A «Бібліотека / прокат»).

## Практичне 2

### Зв'язки моделей

- **Book → Copy:** одна книга має багато примірників через `library.book.copy_ids`; кожен `library.copy` посилається на одну книгу через обов'язкове `book_id`.
- **Copy → Loan:** один примірник може мати багато записів видачі в історії через `library.copy.loan_ids`; кожна видача має обов'язковий `copy_id`.
- **Member → Loan:** один читач може мати багато видач через `library.member.loan_ids`; кожна видача має обов'язковий `member_id`.
- **Member → Contact:** `library.member` делегує поля моделі `res.partner` через `_inherits = {"res.partner": "partner_id"}`. Читач отримує стандартні контактні дані Odoo, а власні дані бібліотеки (наприклад, номер членства) зберігає окремо. `partner_id` обов'язковий.
- **Loan → Book author:** `library.loan.book_author` — related-поле, що читає автора книги через `copy_id.book_id.author`.

### Правила `ondelete`

- `library.copy.book_id` — `restrict`: не можна видалити книгу, доки на неї посилаються примірники; це запобігає втраті бібліографічних даних.
- `library.member.partner_id` — `restrict`: не можна видалити контакт, використаний як читач, доки існує запис читача.
- `library.loan.copy_id` і `library.loan.member_id` — `restrict`: не можна видалити примірник або читача, на яких посилаються записи видачі; історія видач зберігається.

### Промпти

- **Каркас модуля:** «Створи мінімальний модуль Odoo 19 Community у custom_addons/library_rental. Потрібно: __manifest__.py, кореневий __init__.py, models/__init__.py, порожні папки views/ і security/ з файлами .gitkeep. Manifest: name "Library Rental", version "19.0.1.0.0", category "Services", depends ["base"], license "LGPL-3", application True, installable True, data []. Не додавай моделей, демо-даних, controllers чи інших залежностей. Кореневий __init__.py має імпортувати models.»
- **Моделі:** «Odoo 19, модуль custom_addons/library_rental, depends лише base. Створи моделі в окремих файлах і додай імпорти: library.book: name (required), author, isbn (Char), publish_year (Integer), copy_ids. library.copy: book_id (Many2one, required, ondelete='restrict'), inventory_number (required, унікальний), condition (new/good/damaged, default new), loan_ids. _rec_name = inventory_number. library.member: _inherits res.partner через partner_id (required, ondelete='restrict'), membership_number (required, унікальний), loan_ids. library.loan: copy_id і member_id (required, ondelete='restrict'), loan_date (default context_today), due_date (required), return_date, state (active/returned, default active), book_author (related copy_id.book_id.author). Унікальність роби через models.Constraint, не _sql_constraints. Не додавай compute, onchange чи api.constrains.»
- **Доступи й представлення:** «Для чотирьох моделей створи security/ir.model.access.csv (повні права для base.group_user) та views/ з list, form і action для кожної, плюс меню "Бібліотека". Odoo 19: тег <list>, не <tree>; view_mode="list,form"; без attrs і states. У формі книги покажи примірники, у формі видачі book_author. Додай файли в data маніфесту (security першим), version 19.0.1.1.0.»
- **Демо-дані:** «Створи demo/library_demo.xml і додай у ключ demo маніфесту: 4 книги (дві одного автора), по 2–3 примірники, 3 читачі, 5 видач. Дати відносні через eval і relativedelta; є прострочені, активні та повернені. Не більше однієї активної видачі на примірник.»

## AI згенерував без правок

TODO

## Виправлено вручну

TODO
