# Reporting CLI Tool

CLI-утилита для обработки CSV-файлов сотрудников и формирования отчётов.  
Структура проекта основана на разделении уровней: CLI, чтение данных, регистр отчётов и отдельные модули отчётов.

## Запуск программы

Запуск выполняется из корня проекта при помощи следующей команды.

`python -m app.reporting.cli --files <csv1> <csv2> ... --report <report_name>`


Вывод представляет собой таблицу с агрегированными данными.

![Пример](showcase.png)

## Добавление новых отчётов

1. Создать модуль отчёта в каталоге:

    ```app/reporting/reports/<report_name>.py```

2. Определить класс отчёта, реализующий метод:

    ```generate(self, rows) -> list[dict]```

Параметр `rows` — список словарей, считанных из всех CSV-файлов.

3. Зарегистрировать отчёт в реестре, вызвав:
```python
from app.reporting.registry import register_report

@register_report("<report_name>")
class MyReport:
    ...
```
Убедиться, что модуль импортируется в app/reporting/reports/__init__.py.

Запустить:

`python -m app.reporting.cli --files ... --report <report_name>
`

