"""Практическое занятие №1. Задание 2. Сообщения об ошибках.

Каждый пункт намеренно содержит ошибку. Код не падает: ошибка перехватывается
и печатается её настоящее сообщение. Дополнительно проверяется, что получено
именно то сообщение, которое требуется в задании.
"""

import math


# (номер, ожидаемый класс исключения, фрагмент сообщения, исходный код)
ERROR_CASES = [
    (
        "2.1", SyntaxError, "invalid syntax",
        "if True print('ok')",
    ),
    (
        "2.2", SyntaxError, "cannot assign to literal",
        "42 = x",
    ),
    (
        "2.3", NameError, "is not defined",
        "print(unknown_variable)",
    ),
    (
        "2.4", SyntaxError, "unterminated string literal",
        "text = 'hello",
    ),
    (
        "2.5", TypeError, "unsupported operand type(s) for +",
        "1 + '2'",
    ),
    (
        "2.6", IndentationError, "expected an indented block",
        "if True:\nprint('hello')",
    ),
    (
        "2.7", IndentationError,
        "unindent does not match any outer indentation level",
        "def f():\n    if True:\n        print('a')\n      print('b')",
    ),
    (
        "2.8", ValueError, "math domain error",
        "math.log(-1)",
    ),
    (
        "2.9", OverflowError, "math range error",
        "math.exp(10000)",
    ),
]


def trigger_error(source):
    """Выполняет (или компилирует) код и возвращает возникшее исключение."""
    namespace = {"math": math}
    try:
        code = compile(source, "<строка из задания>", "exec")
        exec(code, namespace)
    except Exception as exc:  # здесь исключение — ожидаемый результат
        return exc
    raise AssertionError(f"Код не вызвал ошибку: {source!r}")


def main():

    print("ПРАКТИЧЕСКОЕ ЗАНЯТИЕ №1. ЧАСТЬ 2. СООБЩЕНИЯ ОБ ОШИБКАХ")


    for number, expected_type, expected_text, source in ERROR_CASES:
        error = trigger_error(source)
        message = str(error)
        print(f"{number}. Ожидалось: {expected_type.__name__}: ...{expected_text}...")
        print(f"     Получено:  {type(error).__name__}: {message}")
        assert isinstance(error, expected_type), (
            f"{number}: ожидался {expected_type.__name__}, "
            f"получен {type(error).__name__}"
        )
        assert expected_text in message, (
            f"{number}: в сообщении нет фрагмента {expected_text!r}"
        )
        print("     [OK]\n")

    print("Все 9 сообщений об ошибках воспроизведены.")
    print("Примечание: 2.8 и 2.9 используют math, поэтому math импортирован.")


if __name__ == "__main__":
    main()
