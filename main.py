"""Точка входа для трекера привычек"""

import argparse
import json
import logging
from datetime import date
from pathlib import Path

from src.habitcli import (
    HabitTracker, HabitPipeline, build_result, save_result,
    create_streak_filter, create_frequency_filter,
    create_category_filter, setup_logging,
)


def main(argv=None):
    """Читает аргументы, запускает конвейер и сохраняет результат"""
    parser = argparse.ArgumentParser(description="Трекер привычек")
    parser.add_argument(
        "-i", "--input", required=True, type=Path, help="Входной JSON-файл"
    )
    parser.add_argument(
        "-o", "--output", required=True, type=Path, help="Выходной JSON-файл"
    )
    parser.add_argument(
        "-m", "--mode", required=True,
        choices=["process", "analyze", "stats"],
        help="Фильтрация, анализ привычек или общая статистика",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Подробный лог"
    )
    parser.add_argument("--category", help="Категория привычки")
    parser.add_argument("--min-streak", type=int, help="Минимальная серия")
    parser.add_argument(
        "--min-per-week", type=int, help="Минимум выполнений за неделю"
    )
    parser.add_argument(
        "--date", type=date.fromisoformat, default=date.today(),
        help="Дата расчёта: ГГГГ-ММ-ДД (по умолчанию сегодня)",
    )
    args = parser.parse_args(argv)

    if args.min_streak is not None and args.min_streak < 0:
        parser.error("--min-streak не может быть отрицательным")
    if args.min_per_week is not None and not 0 <= args.min_per_week <= 7:
        parser.error("--min-per-week должен быть от 0 до 7")

    try:
        setup_logging(args.verbose)
        logging.info("Запуск трекера. Режим: %s", args.mode)
        if args.input.resolve() == args.output.resolve():
            raise ValueError("Входной и выходной файлы должны отличаться.")
        tracker = HabitTracker.from_json(args.input)
        logging.info("Загружено привычек: %s", len(tracker))

        filters = []
        if args.category:
            filters.append(create_category_filter(args.category))
        if args.min_streak is not None:
            filters.append(create_streak_filter(args.min_streak, args.date))
        if args.min_per_week is not None:
            filters.append(
                create_frequency_filter(args.min_per_week, args.date)
            )

        habits = HabitPipeline(filters)(tracker)
        if not habits:
            logging.warning("Подходящих привычек нет.")
        result = build_result(habits, args.mode, args.date)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        save_result(result, args.output)
        return 0

    except FileNotFoundError as error:
        logging.error("Файл не найден: %s", error.filename)
        return 1
    except (ValueError, TypeError, KeyError) as error:
        logging.error("Ошибка данных: %s", error)
        return 2
    except OSError as error:
        logging.error("Ошибка работы с файлом: %s", error)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
