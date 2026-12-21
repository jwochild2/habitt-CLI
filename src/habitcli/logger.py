"""Настройка логирования в консоль и файл"""

import logging
from pathlib import Path


def setup_logging(verbose=False, log_path="data/app.log"):
    """Устанавливает INFO или DEBUG и открывает лог на добавление"""
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(path, mode="a", encoding="utf-8"),
        ],
        force=True,
    )
