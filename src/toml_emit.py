"""Вывод значений в формате TOML без сторонних библиотек."""


def format_number(value):
    """Вывести число в обычной записи."""
    text = repr(value)
    if "e" not in text and "E" not in text and "." not in text:
        text += ".0"
    return text


def emit_value(value):
    """Вывести значение: число или массив."""
    if isinstance(value, list):
        inner = ", ".join(emit_value(item) for item in value)
        return "[%s]" % inner
    return format_number(value)


def dump(results):
    """Превратить именованные итоги в текст TOML."""
    lines = []
    for name, value in results:
        lines.append("%s = %s" % (name, emit_value(value)))
    if not lines:
        return ""
    return "\n".join(lines) + "\n"
