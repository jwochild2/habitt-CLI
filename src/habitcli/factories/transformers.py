"""Фабрики фильтров на основе замыканий"""

import logging
from datetime import date

from ..analyzers import current_streak, frequency, get_days


def create_streak_filter(min_streak, today=None):
    """Создаёт фильтр по минимальной текущей серии"""
    today = today or date.today()

    def filter_habits(habits):
        result = []
        for habit in habits:
            if current_streak(get_days(habit, today), today) >= min_streak:
                result.append(habit)
        logging.debug("После фильтра серии: %s", len(result))
        return result
    return filter_habits


def create_frequency_filter(min_per_week, today=None):
    """Создаёт фильтр по частоте за последние семь дней"""
    today = today or date.today()

    def filter_habits(habits):
        result = []
        for habit in habits:
            if frequency(get_days(habit, today), today) >= min_per_week:
                result.append(habit)
        logging.debug("После фильтра частоты: %s", len(result))
        return result
    return filter_habits


def create_category_filter(category):
    """Создаёт фильтр по категории"""
    def filter_habits(habits):
        result = []
        for habit in habits:
            if habit["category"].lower() == category.lower():
                result.append(habit)
        logging.debug("После фильтра категории: %s", len(result))
        return result
    return filter_habits


def create_pipeline(filters):
    """Создаёт функцию, которая применяет все фильтры по очереди"""
    def apply(habits):
        result = list(habits)
        for habit_filter in filters:
            result = habit_filter(result)
        return result
    return apply
