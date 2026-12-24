"""Тесты для транслятора псевдокода в Pascal."""

import unittest
import sys
import os

# Добавляем корневую папку проекта в путь, чтобы импортировать translator
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from translator import translate_to_pascal
from validator import validate_input


class TestTranslator(unittest.TestCase):
    def test_valid_code(self):
        """Корректный код проходит валидацию без исключений."""
        code = (
            "программа. W;\n"
            "переменные x: целые;\n"
            "ввод x;\n"
            "вывод x;\n"
            "конец."
        )
        validate_input(code)  # не должно бросать исключение

    def test_empty_code(self):
        """Пустой код вызывает ValueError."""
        with self.assertRaises(ValueError):
            validate_input("")

    def test_missing_program(self):
        """Код без 'программа' вызывает ValueError."""
        code = "переменные x: целые;\nввод x;\nвывод x;\nконец."
        with self.assertRaises(ValueError):
            validate_input(code)

    def test_missing_input(self):
        """Код без 'ввод' вызывает ValueError."""
        code = "программа. W;\nпеременные x: целые;\nвывод x;\nконец."
        with self.assertRaises(ValueError):
            validate_input(code)

    def test_simple_translation(self):
        """Простой пример переводится в ожидаемый Pascal-код."""
        code = (
            "программа. W;\n"
            "переменные x: целые;\n"
            "ввод x;\n"
            "вывод x;\n"
            "конец."
        )
        result = translate_to_pascal(code)
        self.assertIn("program W;", result)
        self.assertIn("var x: integer;", result)
        self.assertIn("read x;", result)
        self.assertIn("write x;", result)
        self.assertIn("end.", result)


if __name__ == "__main__":
    unittest.main()