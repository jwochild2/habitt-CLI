"""Проверка фабрик фильтров."""

from datetime import date
from unittest import TestCase

from src.habitcli import (
    HabitTracker, create_category_filter, create_frequency_filter,
    create_streak_filter, create_pipeline,
)

DAY = date(2026, 12, 6)


class TestFactories(TestCase):
    def setUp(self):
        self.habits = list(HabitTracker.from_json("data/habits.json"))

    def test_category(self):
        result = create_category_filter("здоровье")(self.habits)
        self.assertEqual(len(result), 2)

    def test_streak(self):
        result = create_streak_filter(2, DAY)(self.habits)
        self.assertEqual(result[0]["name"], "Сон")
        self.assertEqual(len(result), 1)

    def test_frequency(self):
        result = create_frequency_filter(3, DAY)(self.habits)
        self.assertEqual(len(result), 2)

    def test_pipeline_factory(self):
        filters = [
            create_category_filter("здоровье"),
            create_frequency_filter(3, DAY),
        ]
        result = create_pipeline(filters)(self.habits)
        self.assertEqual(len(result), 1)
