#!/usr/bin/env bash
# Запуск тестов проекта

set -e

python -m unittest discover -s tests -p "test_*.py" -v