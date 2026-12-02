"""Тесты TOML-вывода и интерфейса командной строки."""

import unittest

from toml_emit import dump
from tool import translate


class TestToml(unittest.TestCase):
    """Формат выходного TOML."""

    def test_layout(self):
        """По умолчанию только итоги: числа и массивы."""
        text = dump({"A": 1.0}, [1.0, [2.0]])
        self.assertEqual(text, "results = [1.0, [2.0]]\n")

    def test_constants_key(self):
        """Ключ constants добавляет таблицу констант."""
        text = dump({"A": 1.0}, [1.0], True)
        self.assertIn("[constants]", text)
        self.assertIn("A = 1.0", text)

    def test_number(self):
        """Число выводится с точкой."""
        self.assertIn("A = 1.5", dump({"A": 1.5}, [], True))


class TestTool(unittest.TestCase):
    """Сквозные прогоны через translate."""

    def test_empty(self):
        """Пустой ввод даёт пустые итоги без таблицы."""
        out = translate("")
        self.assertEqual(out, "results = []\n")

    def test_demo(self):
        """Пример из двух областей преобразуется."""
        text = ("const SPEED = 3.2e2\n"
                "const LIMITS = #( 1e2, #( 2e2 ) )\n"
                ".{SPEED}.\n.{LIMITS}.\n")
        out = translate(text, True)
        self.assertIn("SPEED = 320.0", out)
        self.assertIn("[100.0, [200.0]]", out)


if __name__ == "__main__":
    unittest.main()
