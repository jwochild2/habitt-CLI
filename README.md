# habitt-CLI - трекер привычек

Консольная программа для отслеживания привычек, расчёта серий и процента выполнения цели

- Автор: Лобанов Егор
- Группа: ИТ-1
- Репозиторий: https://github.com/jwochild2/habitt-CLI



- Создал структуру проекта и добавил привычки
- Написал фильтры, класс HabitTracker, декораторы и конвейер
- Сделал запуск через терминал и запись логов
- Добавил 13 тестов
- Проверил покрытие кода (84%)
- Провёл профилирование программы
- Оформил итоговый отчёт

## Структура

| Файл или папка | Назначение |
|---|---|
| main.py | Запуск программы |
| data/habits.json | Входные данные |
| src/habitcli/analyzers | Класс трекера и расчёты |
| src/habitcli/factories | Фильтры |
| src/habitcli/decorators | Декораторы |
| src/habitcli/pipeline | Конвейер |
| src/habitcli/logger.py | Логирование |
| tests | Тесты |
| profile_project.py | Профилирование |
| REPORT.md | Отчёт |
| examples/demo_usage.sh | Примеры запуска |

Привычки в файле data/habits.json (пример):

| Категория | Привычка | Цель на неделю |
|---|---|---:|
| здоровье | Сон | 7 |
| здоровье | Тренировка | 3 |
| учёба | Лабораторные | 3 |
| учёба | КТ | 2 |

## Формат данных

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

## Запуск

Из корня проекта запусти нужную команду

```bash
python3 main.py -i data/habits.json -o data/output.json -m process --min-streak 3 --date 2026-12-03
python3 main.py -i data/habits.json -o data/output.json -m analyze --category здоровье --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m stats --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m process --min-per-week 3 --date 2026-12-06 -v
```

Программа записывает результат в data/output.json и лог в data/app.log

## Аргументы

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

- process - фильтрация и текущая серия
- analyze - статистика каждой привычки
- stats - общая статистика

## Тесты и профилирование

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m pytest tests/ -v
python3 -m coverage run --source=src,main -m pytest tests/
python3 -m coverage report
python3 profile_project.py
echo '[]' > /tmp/empty.json
python3 main.py -i /tmp/empty.json -o data/output.json -m stats
echo $?
python3 main.py -i data/missing.json -o data/output.json -m stats
echo $?
echo 'abc' > /tmp/wrong.json
python3 main.py -i /tmp/wrong.json -o data/output.json -m stats
echo $?
python3 main.py -i data/habits.json -o data -m stats
echo $?
DEBUG и INFO
python3 main.py -i data/habits.json -o data/output.json -m analyze -v
ERROR 
python3 main.py -i data/habits.json -o data/output.json -m process --category работа
cat data/app.log
python3 -c "from src.habitcli.analyzers.analyzer import completion_percent; print(completion_percent(3, 0))" - деление на 0
профилировавшие - python3 profile_project.py
```

13 тестов, покрытие 84%
