"""Точка входа: файл на учебном языке в TOML-файл."""

import argparse
import sys

from cfgparse import ConfigError, parse
from model import evaluate
from toml_emit import dump


def build_parser():
    """Создать парсер ключей командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного языка в TOML")
    parser.add_argument("--input", required=True,
                        help="путь к входному файлу")
    parser.add_argument("--output", required=True,
                        help="путь к выходному TOML-файлу")
    return parser


def translate(text):
    """Преобразовать текст конфигурации в текст TOML."""
    constants, results = evaluate(parse(text))
    return dump(constants, results)


def run_file(input_path, output_path):
    """Прочитать вход, записать TOML, вернуть код успеха."""
    with open(input_path, encoding="utf-8") as handle:
        text = handle.read()
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(translate(text))
    return 0


def main(argv=None):
    """Разобрать ключи, преобразовать файл, сообщить об ошибках."""
    args = build_parser().parse_args(argv)
    try:
        return run_file(args.input, args.output)
    except OSError as err:
        print("ошибка файла: %s" % err, file=sys.stderr)
        return 1
    except ConfigError as err:
        print("ошибка: %s" % err, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
