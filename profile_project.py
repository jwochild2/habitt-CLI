"""Профилирование проекта через cProfile и timeit"""

import cProfile
import pstats
import timeit
from datetime import date

from src.habitcli import (
    HabitTracker, HabitPipeline, build_result,
    create_category_filter, create_frequency_filter,
)


def main():
    """Измеряет время фильтров и режимов на одинаковых данных"""
    today = date(2026, 12, 6)
    tracker = HabitTracker.from_json("data/habits.json")
    # Увеличиваем список до 400 записей для замеров.
    habits = list(tracker) * 100
    category_filter = create_category_filter("здоровье")
    frequency_filter = create_frequency_filter(2, today)
    pipeline = HabitPipeline([category_filter, frequency_filter])

    def run_mode(mode):
        selected = pipeline(habits)
        return build_result(selected, mode, today)

    print("cProfile: режим analyze, 400 записей, топ-5 функций")
    profiler = cProfile.Profile()
    profiler.runcall(run_mode, "analyze")
    pstats.Stats(profiler).strip_dirs().sort_stats("cumulative").print_stats(5)

    print("timeit: 1000 вызовов фильтров")
    for name, habit_filter in [
        ("category", category_filter), ("frequency", frequency_filter)
    ]:
        seconds = timeit.timeit(lambda: habit_filter(habits), number=1000)
        print(f"{name}: {seconds:.6f} сек.; {seconds:.6f} мс/вызов")

    print("\nСравнение режимов: 100 запусков каждого")
    for mode in ["process", "analyze", "stats"]:
        seconds = timeit.timeit(lambda: run_mode(mode), number=100)
        print(f"{mode}: {seconds:.6f} сек.")


if __name__ == "__main__":
    main()
