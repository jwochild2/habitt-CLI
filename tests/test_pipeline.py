"""Проверка конвейера и режимов работы"""

from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from src.habitcli import (
    HabitTracker, HabitPipeline, create_category_filter, build_result,
)

from main import main

DAY = date(2026, 12, 6)


class TestPipeline(TestCase):
    def setUp(self):
        self.habits = list(HabitTracker.from_json("data/habits.json"))

    def test_pipeline(self):
        pipeline = HabitPipeline([create_category_filter("здоровье")])
        self.assertEqual(len(pipeline(self.habits)), 2)

    def test_process(self):
        result = build_result(self.habits, "process", DAY)
        self.assertEqual(result[0]["current_streak"], 2)

    def test_analyze(self):
        result = build_result(self.habits, "analyze", DAY)
        self.assertEqual(result[1]["done_per_week"], 2)

    def test_stats(self):
        result = build_result([], "stats", DAY)
        self.assertEqual(result["average_completion_percent"], 0)

    def test_missing_file(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "missing.json"
            code = main(["-i", str(path), "-o", "data/output.json",
                         "-m", "stats"])
            self.assertEqual(code, 1)
