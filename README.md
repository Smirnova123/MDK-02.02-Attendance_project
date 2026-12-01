# Система учёта посещаемости студентов

Практическая работа №3: разработка тестовых модулей (pytest).

## Модули
- `attendance.attendance_calc` — расчёт процента посещаемости.
- `attendance.data_validation` — проверка корректности исходных данных.

## Запуск
```bash
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest -v