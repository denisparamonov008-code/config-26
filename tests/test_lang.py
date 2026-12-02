"""Тесты вычисления констант и выражений."""

import unittest

from cfgparse import ConfigError
from model import evaluate


def run(text):
    """Разобрать и вычислить текст, вернуть именованные итоги."""
    from cfgparse import parse
    return evaluate(parse(text))


class TestValues(unittest.TestCase):
    """Числа с экспонентой и массивы вычисляются."""

    def test_named(self):
        """Ссылка на константу даёт переменную с её именем."""
        out = run("const A = 1.5e3\n.{A}.\n")
        self.assertEqual(out, [("A", 1500.0)])

    def test_nested(self):
        """Вложенный массив вычисляется."""
        out = run("const M = #( 1e0, #( 2e0 ) )\n.{M}.\n")
        self.assertEqual(out, [("M", [1.0, [2.0]])])

    def test_forward_ref(self):
        """Ссылка вперёд разрешается двухпроходно."""
        out = run("const A = .{B}.\nconst B = 3e0\n.{A}.\n")
        self.assertEqual(out, [("A", 3.0)])

    def test_anonymous(self):
        """Безымянное выражение получает имя result_N."""
        out = run("#( 1e0 )\n2e0\n")
        self.assertEqual(out, [("result_1", [1.0]),
                               ("result_2", 2.0)])

    def test_plain_number(self):
        """Обычное число без экспоненты считается."""
        out = run("const A = 220\n.{A}.\n")
        self.assertEqual(out, [("A", 220.0)])


class TestErrors(unittest.TestCase):
    """Ошибки вычисления понятны."""

    def test_unknown_name(self):
        """Неизвестное имя даёт ошибку."""
        with self.assertRaises(ConfigError):
            run(".{Нет}\n")

    def test_redefine(self):
        """Повторное объявление запрещено."""
        with self.assertRaises(ConfigError):
            run("const A = 1e0\nconst A = 2e0\n")

    def test_cycle(self):
        """Кольцевая ссылка обнаруживается."""
        with self.assertRaises(ConfigError):
            run("const A = .{B}.\nconst B = .{A}.\n.{A}.\n")

    def test_double_name(self):
        """Два итога с одним именем запрещены."""
        with self.assertRaises(ConfigError):
            run("const A = 1e0\n.{A}.\n.{A}.\n")


if __name__ == "__main__":
    unittest.main()
