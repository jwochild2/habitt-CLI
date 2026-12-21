"""Конвейер фильтрации, анализа и сохранения результата"""

import json
import logging
from datetime import date
from pathlib import Path

from ..analyzers import (
    HabitTracker, group_by_category, current_streak, get_days,
)
from ..decorators import log_calls, measure_time
from ..factories import create_pipeline


class HabitPipeline:
    """Применяет список фильтров к привычкам"""

    def __init__(self, filters=None):
        self._filters = list(filters or [])

    @log_calls
    @measure_time
    def __call__(self, habits):
        return create_pipeline(self._filters)(habits)


def build_result(habits, mode, today=None):
    """Возвращает результат выбранного режима работы"""
    # Данные уже проверены при загрузке файла
    tracker = HabitTracker(habits)
    today = today or date.today()

    if mode == "process":
        # Для process нужна только текущая серия, не вся статистика.
        result = []
        for habit in tracker:
            days = get_days(habit, today)
            item = habit.copy()
            item["current_streak"] = current_streak(days, today)
            result.append(item)
        return result

    metrics = tracker(today)
    if mode == "analyze":
        return metrics

    if mode == "stats":
        total_percent = sum(item["completion_percent"] for item in metrics)
        return {
            "total_habits": len(tracker),
            "longest_streak": max(
                (item["longest_streak"] for item in metrics), default=0
            ),
            "average_completion_percent": (
                round(total_percent / len(tracker), 2) if tracker else 0
            ),
            "categories": group_by_category(tracker),
        }

    raise ValueError("Неизвестный режим работы.")


def save_result(result, path):
    """Сохраняет результат в JSON-файл"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding="utf-8")
    logging.info("Результат сохранён: %s", path)
