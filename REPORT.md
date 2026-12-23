# Итоговый проект: habitt-CLI

## 1. Титульная часть

| Поле | Значение |
|---|---|
| Название | habitt-CLI |
| Предметная область | Трекер привычек |
| Автор | [Фамилия Имя] |
| Группа | [номер группы] |
| Репозиторий | https://github.com/jwochild2/habitt-CLI |
| Дата | [дата сдачи] |
| Версия | 1.0.0 |

## 2. Описание предметной области

Программа помогает отслеживать привычки, считать серии выполнений и процент выполнения цели

Текущая серия - количество дней подряд до сегодняшнего или вчерашнего дня

Самая длинная серия - максимальное количество дней подряд

Процент выполнения - количество выполнений за последние 7 дней / цель * 100, максимум 100%

Данные хранятся в JSON, так как в нём удобно записывать списки и словари

| Поле | Тип | Значение |
|---|---|---|
| name | str | Название привычки |
| category | str | Категория |
| goal_per_week | int | Цель на неделю от 1 до 7 |
| dates | list | Даты выполнения |

Привычки в файле data/habits.json (пример):

| Категория | Привычка | Цель на неделю |
|---|---|---:|
| здоровье | Сон | 7 |
| здоровье | Тренировка | 3 |
| учёба | Лабораторные | 3 |
| учёба | КТ | 2 |

Пример входных данных:

```json
[
  {
    "name": "Сон",
    "category": "здоровье",
    "goal_per_week": 7,
    "dates": ["2026-12-01", "2026-12-02", "2026-12-03"]
  }
]
```

## 3. Архитектура проекта

```text
habitt-CLI/
├── main.py
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── profile_project.py
├── data/habits.json
├── src/habitcli/
│   ├── __init__.py
│   ├── factories/transformers.py
│   ├── decorators/tools.py
│   ├── analyzers/analyzer.py
│   ├── pipeline/processor.py
│   └── logger.py
├── tests/
│   ├── test_factories.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/demo_usage.sh
```

| Модуль | Назначение | ЛР |
|---|---|---|
| analyzer.py | HabitTracker и статистика | 7, 9 |
| transformers.py | Фильтры | 8 |
| tools.py | Декораторы | 8 |
| processor.py | Конвейер и сохранение | 8, 10 |
| main.py | CLI и обработка ошибок | 10 |
| logger.py | Логирование | 11 |
| profile_project.py | Профилирование | 11 |
| tests | Проверка кода | 12 |

Загрузка JSON -> фильтрация -> расчёт серий и статистики -> сохранение JSON

Фабрики:

- create_category_filter - фильтр по категории
- create_streak_filter - фильтр по текущей серии
- create_frequency_filter - фильтр по частоте
- create_pipeline - последовательное применение фильтров

Декораторы:

- log_calls - лог вызовов
- count_calls - подсчёт вызовов
- measure_time - измерение времени, новый декоратор

Класс-методы: HabitTracker.from_json и HabitTracker.from_habits_list

Магические методы HabitTracker: __len__, __str__, __call__, __iter__

Список привычек хранится в атрибуте _habits, фильтры хранятся в _filters

### Аргументы CLI

| Аргумент | Назначение |
|---|---|
| -i, --input | Входной файл, обязательно |
| -o, --output | Выходной файл, обязательно |
| -m, --mode | Режим, обязательно |
| --category | Фильтр категории |
| --min-streak | Минимальная серия |
| --min-per-week | Минимум выполнений за 7 дней |
| --date | Дата расчёта, по умолчанию сегодня |
| -v, --verbose | Подробный лог |
| -h, --help | Справка |

Коды выхода: 0 - успех, 1 - файл не найден, 2 - ошибка данных, 3 - ошибка работы с файлами

## 4. Результаты тестирования

| Показатель | Значение |
|---|---:|
| Всего тестов | 13 |
| Пройдено | 13 |
| Провалено | 0 |
| Покрытие | 84% |

```text
.............                                                            [100%]
13 passed in 0.01s
```

Команда проверки покрытия:

```bash
python3 -m coverage run --source=src,main -m pytest tests/
python3 -m coverage report
```

```text
Name                                     Stmts   Miss  Cover
------------------------------------------------------------
main.py                                     53     25    53%
src/habitcli/__init__.py                     7      0   100%
src/habitcli/analyzers/__init__.py           2      0   100%
src/habitcli/analyzers/analyzer.py          82      9    89%
src/habitcli/decorators/__init__.py          2      0   100%
src/habitcli/decorators/tools.py            25      0   100%
src/habitcli/factories/__init__.py           2      0   100%
src/habitcli/factories/transformers.py      39      0   100%
src/habitcli/logger.py                       6      0   100%
src/habitcli/pipeline/__init__.py            2      0   100%
src/habitcli/pipeline/processor.py          38      6    84%
------------------------------------------------------------
TOTAL                                      258     40    84%
```

| Тесты | Количество | Что проверяется |
|---|---:|---|
| test_factories.py | 4 | Фильтры и фабрика конвейера |
| test_analyzers.py | 4 | Класс-методы, расчёты и цель 0 |
| test_pipeline.py | 5 | Конвейер, режимы, пустой ввод и отсутствующий файл |

Меньше всего покрыт main.py, рабочие команды проверены вручную, не все ошибки покрыты тестами

## 5. Результаты профилирования

Команда: `python3 profile_project.py`

Для замеров взято 400 записей

cProfile показывает топ-5 функций, timeit измеряет скорость двух фильтров и трёх режимов

```text
cProfile: режим analyze, 400 записей, топ-5 функций
         8978 function calls in 0.001 seconds

   Ordered by: cumulative time
   List reduced from 58 to 5 due to restriction <5>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    0.001    0.001 profile_project.py:24(run_mode)
      201    0.000    0.000    0.001    0.000 tools.py:10(wrapper)
        1    0.000    0.000    0.001    0.001 processor.py:27(build_result)
        1    0.000    0.000    0.001    0.001 analyzer.py:132(__call__)
      200    0.000    0.000    0.001    0.000 tools.py:19(wrapper)


timeit: 1000 вызовов фильтров
category: 0.028738 сек.; 0.028738 мс/вызов
frequency: 0.259332 сек.; 0.259332 мс/вызов

Сравнение режимов: 100 запусков каждого
process: 0.030235 сек.
analyze: 0.061986 сек.
stats: 0.062445 сек.
```

Оптимизация: в process рассчитывается только текущая серия, а не вся статистика

Даты привычки преобразуются один раз для расчёта показателей

Рекомендация - заранее преобразовывать даты для повторных фильтров при большом количестве данных

## 6. Выводы

Удалось сделать трекер привычек, три режима работы, логирование, тестирование и профилирование

Не все ошибочные ситуации покрыты тестами

В будущем можно добавить отметку привычки через терминал

## Приложение А. Примеры запуска

```bash
python3 main.py -i data/habits.json -o data/output.json -m process --min-streak 3 --date 2026-12-03
python3 main.py -i data/habits.json -o data/output.json -m analyze --category здоровье --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m stats --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m process --min-per-week 3 --date 2026-12-06 -v
```

## Приложение Б. Пример лога

```text
[2026-12-23 16:33:16] [INFO] Запуск трекера. Режим: process
[2026-12-23 16:33:16] [INFO] Загружено привычек: 4
[2026-12-23 16:33:16] [DEBUG] Вызов __call__
[2026-12-23 16:33:16] [DEBUG] После фильтра частоты: 2
[2026-12-23 16:33:16] [DEBUG] __call__: 0.000175 сек.
[2026-12-23 16:33:16] [INFO] Результат сохранён: data/output.json
```

## Приложение В. История коммитов

Коммиты до оформления итогового отчёта

```text
a0a71b5 feat: добавить класс, фильтры и конвейер
ba91185 chore: создать проект и добавить привычки
aa8b4fa merge: добавить основу трекера
22fead0 feat: добавить запуск программы через терминал
82c36fe merge: завершить первый этап
388f8a8 test: добавить тесты и зависимости
8421b47 perf: добавить профилирование
```
