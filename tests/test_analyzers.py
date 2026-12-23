"""Проверка класса трекера и граничных случаев"""

from datetime import date
from unittest import TestCase

from src.habitcli import HabitTracker
from src.habitcli.analyzers import completion_percent

DAY = date(2026, 12, 6)


class TestAnalyzer(TestCase):
    def test_from_json(self):
        tracker = HabitTracker.from_json("data/habits.json")
        self.assertEqual(len(tracker), 4)
        self.assertEqual(str(tracker), "Трекер привычек: 4")

    def test_from_list(self):
        tracker = HabitTracker.from_habits_list([])
        self.assertEqual(len(tracker), 0)

    def test_call(self):
        tracker = HabitTracker.from_json("data/habits.json")
        result = tracker(DAY)
        self.assertEqual(result[0]["current_streak"], 2)
        self.assertEqual(result[0]["longest_streak"], 3)
        self.assertEqual(result[0]["completion_percent"], 71.43)

    def test_zero_goal(self):
        self.assertEqual(completion_percent(3, 0), 0)
