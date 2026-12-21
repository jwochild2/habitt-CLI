"""Декораторы для функций проекта"""

import logging
from functools import wraps
from time import perf_counter


def log_calls(func):
    """Записывает название вызванной функции в лог"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.debug("Вызов %s", func.__name__)
        return func(*args, **kwargs)
    return wrapper


def count_calls(func):
    """Считает количество вызовов функции"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def measure_time(func):
    """Измеряет время выполнения функции"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        elapsed = perf_counter() - start
        logging.debug("%s: %.6f сек.", func.__name__, elapsed)
        return result
    return wrapper
