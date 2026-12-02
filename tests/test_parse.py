"""Тесты грамматики: разбор без вычисления значений."""

import unittest

from cfgparse import ConfigError, parse


class TestParse(unittest.TestCase):
    """Дерево строится для всех конструкций языка."""

    def test_all_constructs(self):
        """Число, массив, имя и ссылка разбираются."""
        text = ("const A = #( 1.5e0, .{B}. )\n"
                "const B = -2.5E-2\n"
                ".{A}.\n")
        tree = parse(text)
        self.assertEqual(tree.data, "start")

    def test_nested_arrays(self):
        """Вложенные массивы разбираются."""
        tree = parse("const M = #( 1e0, #( 2e0 ) )\n")
        self.assertEqual(tree.data, "start")

    def test_broken_number(self):
        """Обычное число без экспоненты тоже принимается."""
        tree = parse("const A = 1.5\n")
        self.assertEqual(tree.data, "start")

    def test_hint_number(self):
        """Мусор после числа даёт подсказку про экспоненту."""
        with self.assertRaises(ConfigError) as ctx:
            parse("const A = 1.5e\n")
        self.assertIn("подсказка", str(ctx.exception))

    def test_hint_name(self):
        """Строчное имя даёт подсказку про заглавные буквы."""
        with self.assertRaises(ConfigError) as ctx:
            parse("const speed = 1e0\n")
        self.assertIn("заглавными", str(ctx.exception))

    def test_empty_ok(self):
        """Пустой ввод разбирается в пустое дерево."""
        self.assertEqual(parse("").children, [])


if __name__ == "__main__":
    unittest.main()
