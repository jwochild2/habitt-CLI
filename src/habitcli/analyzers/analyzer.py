"""Класс трекера и функции для расчёта статистики"""

import json
from datetime import date, timedelta
from pathlib import Path

from ..decorators import count_calls, log_calls


def get_days(habit, today=None):
    """Возвращает уникальные даты выполнения без будущих дат"""
    today = today or date.today()
    days = {date.fromisoformat(day) for day in habit["dates"]}
    return {day for day in days if day <= today}


def current_streak(days, today):
    """Считает серию подряд до сегодняшнего или вчерашнего дня"""
    if today not in days:
        today -= timedelta(days=1)

    count = 0
    while today in days:
        count += 1
        today -= timedelta(days=1)
    return count


def longest_streak(days):
    """Находит самую длинную серию дней подряд"""
    best = 0
    count = 0
    previous = None
    for day in sorted(days):
        if previous is not None and day - previous == timedelta(days=1):
            count += 1
        else:
            count = 1
        best = max(best, count)
        previous = day
    return best


def frequency(days, today):
    """Считает выполненные дни за последние семь дней"""
    start = today - timedelta(days=6)
    return sum(start <= day <= today for day in days)


def completion_percent(done, goal):
    """Считает процент выполнения недельной цели"""
    if goal <= 0:
        return 0.0
    return round(min(done / goal * 100, 100), 2)


def group_by_category(habits):
    """Группирует названия привычек по категориям"""
    groups = {}
    for habit in habits:
        category = habit["category"]
        if category not in groups:
            groups[category] = []
        groups[category].append(habit["name"])
    return groups


@log_calls
@count_calls
def habit_stats(habit, today=None):
    """Считает показатели одной привычки"""
    today = today or date.today()

    # Даты разбираем один раз для всех расчётов.
    days = get_days(habit, today)
    done = frequency(days, today)
    return {
        "name": habit["name"],
        "category": habit["category"],
        "current_streak": current_streak(days, today),
        "longest_streak": longest_streak(days),
        "done_per_week": done,
        "goal_per_week": habit["goal_per_week"],
        "completion_percent": completion_percent(
            done, habit["goal_per_week"]
        ),
    }


class HabitTracker:
    """Хранит список привычек и рассчитывает показатели"""

    def __init__(self, habits):
        self._habits = list(habits)

    @classmethod
    def from_json(cls, path):
        """Создаёт трекер из JSON-файла"""
        text = Path(path).read_text(encoding="utf-8")
        return cls.from_habits_list(json.loads(text))

    @classmethod
    def from_habits_list(cls, habits):
        """Создаёт трекер из готового списка привычек"""
        if not isinstance(habits, list):
            raise ValueError("Входные данные должны быть списком.")

        for habit in habits:
            if not isinstance(habit, dict):
                raise ValueError("Привычка должна быть словарём")
            for field in ["name", "category"]:
                if not isinstance(habit[field], str) or not habit[field]:
                    raise ValueError("Укажите название и категорию")
            goal = habit["goal_per_week"]
            if type(goal) is not int or not 1 <= goal <= 7:
                raise ValueError("Цель должна быть целым числом от 1 до 7")
            if not isinstance(habit["dates"], list):
                raise ValueError("Даты должны быть списком")
            for day in habit["dates"]:
                date.fromisoformat(day)
        return cls(habits)

    def __len__(self):
        return len(self._habits)

    def __str__(self):
        return f"Трекер привычек: {len(self)}"

    def __iter__(self):
        return iter(self._habits)

    def __call__(self, today=None):
        return [habit_stats(habit, today) for habit in self]
