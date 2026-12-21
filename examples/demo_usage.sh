#!/bin/sh
# Запускать из корня проекта.
set -e
python3 main.py -i data/habits.json -o data/output.json -m process --min-streak 3 --date 2026-12-03
python3 main.py -i data/habits.json -o data/output.json -m analyze --category здоровье --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m stats --date 2026-12-06
python3 main.py -i data/habits.json -o data/output.json -m process --min-per-week 3 --date 2026-12-06 -v
