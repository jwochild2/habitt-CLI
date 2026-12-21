"""Консольный трекер привычек"""

from .analyzers import HabitTracker
from .factories import (
    create_streak_filter, create_frequency_filter,
    create_category_filter, create_pipeline,
)
from .pipeline import HabitPipeline, build_result, save_result
from .logger import setup_logging
from .decorators import count_calls, log_calls, measure_time

__version__ = "1.0.0"

__all__ = [
    "HabitTracker", "HabitPipeline", "build_result", "save_result",
    "create_streak_filter", "create_frequency_filter",
    "create_category_filter", "create_pipeline", "setup_logging",
    "count_calls", "log_calls", "measure_time",
]
