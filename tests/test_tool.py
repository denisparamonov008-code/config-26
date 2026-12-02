"""Тесты TOML-вывода и интерфейса командной строки."""

import unittest

from toml_emit import dump
from tool import translate


class TestToml(unittest.TestCase):
    """Формат выходного TOML."""

    def test_layout(self):
        """Каждый итог — переменная TOML с именем."""
        text = dump([("A", 1.0), ("B", [2.0])])
        self.assertEqual(text, "A = 1.0\nB = [2.0]\n")

    def test_number(self):
        """Число выводится с точкой."""
        self.assertIn("A = 1.5", dump([("A", 1.5)]))


class TestTool(unittest.TestCase):
    """Сквозные прогоны через translate."""

    def test_empty(self):
        """Пустой ввод даёт пустой выход."""
        self.assertEqual(translate(""), "")

    def test_demo(self):
        """Пример из двух областей преобразуется."""
        text = ("const SPEED = 3.2e2\n"
                "const LIMITS = #( 1e2, #( 2e2 ) )\n"
                ".{SPEED}.\n.{LIMITS}.\n")
        out = translate(text)
        self.assertIn("SPEED = 320.0", out)
        self.assertIn("LIMITS = [100.0, [200.0]]", out)


if __name__ == "__main__":
    unittest.main()
