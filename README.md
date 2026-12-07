# Library Rental

Модуль Odoo 19 Community для курсу «ERP-CRM системи» (Трек A «Бібліотека / прокат»).

## Практичне 2

### Зв'язки моделей і причини вибору

- **Book → Copy → Loan:** одна книга має багато примірників (`library.book.copy_ids` → `library.copy.book_id`), а один примірник може мати багато видач в історії (`library.copy.loan_ids` → `library.loan.copy_id`). Це зв'язки 1:N; обмеження моделі не дозволяє більше однієї активної видачі для одного примірника.
- **Member → Loan:** один читач має багато видач (`library.member.loan_ids` → `library.loan.member_id`), щоб зберігати історію позик.
- **Loan → Book author:** `library.loan.book_author` читає автора через `copy_id.book_id.author`, не дублюючи дані книги у видачі.
- **`ondelete="restrict"` для `library.copy.book_id`:** не дозволяє видалити книгу, доки існують примірники; зберігає бібліографічні дані та їх зв'язок з екземплярами.
- **`ondelete="restrict"` для `library.member.partner_id`:** захищає контакт `res.partner`, який використовується як читач.
- **`ondelete="restrict"` для `library.loan.copy_id`:** захищає примірник, на який посилається історія видач.
- **`ondelete="restrict"` для `library.loan.member_id`:** захищає читача, на якого посилається історія видач.
- **`_inherits` у `library.member`:** делегує поля `res.partner` через `partner_id`, щоб повторно використовувати стандартні контактні дані Odoo без дублювання; бібліотечні поля, як-от `membership_number`, лишаються в окремій моделі читача.

### Мої промпти

**Створення моделей**

```text
Odoo 19, custom_addons/library_rental, depends лише base. Спершу прочитай наявний код; створюй тільки те, чого бракує, і не видаляй compute, onchange та constrains.
library.book: name (required), author, isbn, publish_year (Integer), copy_ids.
library.copy: book_id (required, ondelete='restrict'), inventory_number (required, унікальний), condition (new/good/damaged з українськими назвами), loan_ids; _rec_name = inventory_number.
library.member: _inherits res.partner через partner_id (required, ondelete='restrict'), membership_number (required, унікальний), loan_ids.
library.loan: copy_id і member_id (required, ondelete='restrict'), loan_date (default context_today), due_date, return_date, state (active/returned, default active), book_author (related copy_id.book_id.author).
Унікальність через models.Constraint.
```

**Демо-дані**

```text
Перевір demo/library_demo.xml і ключ demo в маніфесті: 4 книги (дві одного автора), по 2–3 примірники, 3 читачі, 5 видач з відносними датами (є прострочені, активні, повернені). Не більше однієї active видачі на примірник. Якщо due_date є compute, не задавай його вручну.
```

## AI згенерував без правок

TODO

## Виправлено вручну

TODO

## Практичне 3

- Термін видачі — 14 днів (`LOAN_DAYS = 14`), штраф за прострочення — 5 грн/день (`FINE_PER_DAY = 5.0`).
- Обмеження:
  - для одного примірника дозволена лише одна активна видача, тож зайнятий примірник не можна видати повторно;
  - `due_date` має бути пізніше `loan_date`, щоб термін видачі був коректним;
  - `return_date` не може бути раніше `loan_date`, щоб уникнути помилкових дат.
- `onchange` показує попередження користувачу, а цілісність даних забезпечують серверні `@api.constrains`.
- Код згенеровано AI-асистентом Claude.
- **Виправлено вручну:** лише власні зміни або «без змін».
