# Library Rental

Каркас модуля Odoo 19 Community для курсу «ERP-CRM системи» (Трек A «Бібліотека / прокат»).

## Що згенерував AI-асистент

Асистент: GitHub Copilot. Промпт для каркасу:

```text
Створи мінімальний модуль Odoo 19 Community у custom_addons/library_rental.
Потрібно: __manifest__.py, кореневий __init__.py, models/__init__.py, порожні папки views/ і security/ з файлами .gitkeep.
Manifest: name "Library Rental", version "19.0.1.0.0", category "Services", depends ["base"], license "LGPL-3", application True, installable True, data [].
Не додавай моделей, демо-даних, controllers чи інших залежностей. Кореневий __init__.py має імпортувати models.
```

Створені файли:
- `__manifest__.py`
- `__init__.py`
- `models/__init__.py`
- `views/.gitkeep`
- `security/.gitkeep`

## Що я виправив вручну

TODO: зміни в manifest чи структурі після перевірки.

Налаштування середовища: пакет `rl-renderPM` не збирався на Windows, тому залежності встановлено з `requirements-win.txt` (без нього), а замість нього додано `rlPyCairo`.
