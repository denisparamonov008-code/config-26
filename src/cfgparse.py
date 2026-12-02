"""Разбор текста учебного конфигурационного языка через Lark."""

import os
import re

from lark import Lark, LexError, UnexpectedInput

GRAMMAR_NAME = "grammar.lark"

HINT_NUMBER = "подсказка: числа пишутся с экспонентой, например 2.2e2"
HINT_NAME = "подсказка: имена пишутся заглавными буквами, например SPEED"


class ConfigError(Exception):
    """Ошибка входного текста с понятным сообщением."""


def hint_for(head):
    """Подсказать формат чисел и имён по символу ошибки."""
    found = re.search(r"No terminal (?:defined for|matches) '(.)'", head)
    if not found:
        return ""
    char = found.group(1)
    if char.isdigit():
        return " " + HINT_NUMBER
    if char.isalpha():
        return " " + HINT_NAME
    return ""


def grammar_path():
    """Путь к файлу грамматики рядом с модулем."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, GRAMMAR_NAME)


def load_parser():
    """Построить Lark-парсер по файлу грамматики."""
    with open(grammar_path(), encoding="utf-8") as handle:
        text = handle.read()
    return Lark(text, parser="lalr", maybe_placeholders=False)


def parse(text):
    """Разобрать текст, вернуть дерево. Ошибки как ConfigError."""
    try:
        return load_parser().parse(text)
    except (LexError, UnexpectedInput) as err:
        lines = str(err).splitlines()
        head = lines[0] if lines else "неожиданный конец ввода"
        text = "синтаксическая ошибка: %s%s" % (head, hint_for(head))
        raise ConfigError(text) from err
