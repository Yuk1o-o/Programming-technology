"""Практическое занятие №1. Задание 3. Арифметика.

Реализованы все пункты 3.1-3.10: умножение сложениями, наивное и быстрое
умножение, быстрое возведение в степень, умножение 16-битных чисел через
8-битные, алгоритм Карацубы и генераторы программ.
"""

import random


# 3.1-3.3. Умножение только сложениями и вычитаниями

def mul12(x):
    """12 * x: четыре сложения, линейная последовательность присваиваний."""
    a = x + x          # 2x
    b = a + a          # 4x
    c = b + b          # 8x
    return c + b       # 12x


def times16(x):
    """16 * x: четыре сложения (четыре удвоения)."""
    a = x + x          # 2x
    b = a + a          # 4x
    c = b + b          # 8x
    return c + c       # 16x


def mul15(x):
    """15 * x: три сложения и два вычитания.

    8x - (x - 8x) = 16x - x = 15x. Унарный минус не используется.
    """
    a = x + x          # 2x   (сложение 1)
    b = a + a          # 4x   (сложение 2)
    c = b + b          # 8x   (сложение 3)
    d = x - c          # -7x  (вычитание 1)
    return c - d       # 15x  (вычитание 2)



# 3.4. Исправленное «наивное» умножение

def naive_mul(x, y):
    """Умножение через повторное сложение.

    В исходном коде были ошибки: r = 1 вместо 0, лишняя точка с запятой,
    неверный диапазон range(0, y - 1), отсутствие двоеточия, слово end,
    а также изменение x вместо накопления результата.
    """
    sign = -1 if y < 0 else 1
    result = 0
    for _ in range(abs(y)):
        result += x
    return sign * result



# 3.5-3.6. Быстрое умножение и возведение в степень

def fast_mul(x, y):
    """Двоичное умножение «в столбик» без рекурсии."""
    sign = -1 if (x < 0) ^ (y < 0) else 1
    x, y = abs(x), abs(y)
    result = 0
    while y:
        if y & 1:             # младший бит множителя равен 1
            result += x
        x <<= 1                # сдвиг влево эквивалентен умножению на 2
        y >>= 1
    return sign * result


def fast_pow(x, n):
    """Быстрое возведение в степень (binary exponentiation)."""
    if n < 0:
        return 1 / fast_pow(x, -n)
    result = 1
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result



# 3.7. Умножение 16-битных чисел через 8-битные

def mul_bits(x, y, bits):
    """Имитация умножения с ограниченной разрядностью аргументов."""
    x &= (2 ** bits - 1)
    y &= (2 ** bits - 1)
    return x * y


def mul16(x, y):
    """Умножение двух 16-битных чисел за четыре 8-битных умножения.

    x = x1 * 256 + x0, y = y1 * 256 + y0.
    x*y = x0*y0 + (x0*y1 + x1*y0) * 256 + x1*y1 * 65536.
    """
    x &= 0xFFFF
    y &= 0xFFFF
    x0, x1 = x & 0xFF, x >> 8
    y0, y1 = y & 0xFF, y >> 8

    low = mul_bits(x0, y0, 8)
    cross = mul_bits(x0, y1, 8) + mul_bits(x1, y0, 8)
    high = mul_bits(x1, y1, 8)
    return low + (cross << 8) + (high << 16)



# 3.8. Алгоритм Карацубы

def mul16k(x, y):
    """Умножение 16-битных чисел по Карацубе: три умножения.

    x = a * 256 + b, y = c * 256 + d.
    ac, bd и (a+b)(c+d) — три произведения. Средний коэффициент:
        ad + bc = (a+b)(c+d) - ac - bd.
    Суммы a+b и c+d могут занимать 9 бит, поэтому для них используется
    mul_bits(..., 9); самих умножений по-прежнему три.
    """
    x &= 0xFFFF
    y &= 0xFFFF
    a, b = x >> 8, x & 0xFF
    c, d = y >> 8, y & 0xFF

    ac = mul_bits(a, c, 8)
    bd = mul_bits(b, d, 8)
    cross = mul_bits(a + b, c + d, 9) - ac - bd
    return (ac << 16) + (cross << 8) + bd



# 3.9-3.10. Генераторы программ

def fast_mul_gen(y, show=True):
    """Генерирует текст функции f(x), умножающей x на константу y.

    Используется двоичное разложение y: значение x последовательно удваивается,
    а те степени двойки, которые входят в y, прибавляются к результату.
    Первое слагаемое присваивается напрямую, чтобы не тратить сложение на
    прибавление к нулю.
    """
    bits = bin(abs(y))[2:][::-1]
    lines = [
        f"# f(x) = {y} * x",
        "def f(x):",
        "    result = 0",
        "    value = x",
    ]

    first = True
    for i, bit in enumerate(bits):
        if bit == "1":
            if first:
                lines.append("    result = value")
                first = False
            else:
                lines.append("    result = result + value")
        if i != len(bits) - 1:
            lines.append("    value = value + value")

    if y < 0:
        lines.append("    result = 0 - result")
    lines.append("    return result")
    source = "\n".join(lines)

    if show:
        print(f"\nСгенерированный код для y = {y}:")
        print(source)
    return source


def fast_pow_gen(n, show=True):
    """Генерирует программу f(x) = x ** n.

    Это тот же приём, что и в fast_mul_gen: двоичное разложение показателя,
    но удвоение значения заменяется возведением в квадрат, а сложение —
    умножением. Количество операций зависит от двоичной длины n.
    """
    bits = bin(abs(n))[2:][::-1]
    lines = [
        f"# f(x) = x ** {n}",
        "def f(x):",
        "    result = 1",
        "    value = x",
    ]

    first = True
    for i, bit in enumerate(bits):
        if bit == "1":
            if first:
                lines.append("    result = value")
                first = False
            else:
                lines.append("    result = result * value")
        if i != len(bits) - 1:
            lines.append("    value = value * value")

    if n < 0:
        lines.append("    return 1 / result")
    else:
        lines.append("    return result")
    source = "\n".join(lines)

    if show:
        print(f"\nСгенерированный код для n = {n}:")
        print(source)
    return source


def compile_function(source):
    """Выполняет сгенерированный текст и возвращает функцию f."""
    namespace = {}
    exec(source, namespace)
    return namespace["f"]



# Автоматическое тестирование

def test_all():
    random.seed(12345)

    # 3.1-3.3
    for x in list(range(-20, 21)) + [random.randint(-10 ** 6, 10 ** 6)
                                     for _ in range(1000)]:
        assert mul12(x) == 12 * x
        assert times16(x) == 16 * x
        assert mul15(x) == 15 * x

    # 3.4
    for _ in range(3000):
        a = random.randint(-500, 500)
        b = random.randint(-500, 500)
        assert naive_mul(a, b) == a * b, (a, b, naive_mul(a, b))

    # 3.5
    for _ in range(5000):
        a = random.randint(-10 ** 6, 10 ** 6)
        b = random.randint(-10 ** 6, 10 ** 6)
        assert fast_mul(a, b) == a * b, (a, b)

    # 3.6
    for _ in range(500):
        base = random.randint(-50, 50)
        power = random.randint(0, 20)
        assert fast_pow(base, power) == base ** power, (base, power)

    # 3.7 и 3.8
    edges = [0, 1, 2, 255, 256, 257, 32767, 32768, 65534, 65535]
    for a in edges:
        for b in edges:
            assert mul16(a, b) == a * b, (a, b)
            assert mul16k(a, b) == a * b, (a, b)
    for _ in range(20000):
        a = random.randint(0, 0xFFFF)
        b = random.randint(0, 0xFFFF)
        assert mul16(a, b) == a * b, (a, b)
        assert mul16k(a, b) == a * b, (a, b)

    # 3.9
    for y in range(-50, 51):
        f = compile_function(fast_mul_gen(y, show=False))
        for _ in range(20):
            x = random.randint(-1000, 1000)
            assert f(x) == y * x, (y, x, f(x))

    # 3.10
    for n in range(0, 20):
        f = compile_function(fast_pow_gen(n, show=False))
        for _ in range(20):
            x = random.randint(-20, 20)
            assert f(x) == x ** n, (n, x, f(x))

    print("Автоматические тесты 3.1-3.10 пройдены.")


def main():
    print("ПРАКТИЧЕСКОЕ ЗАНЯТИЕ №1. ЧАСТЬ 3. АРИФМЕТИКА")

    print("\n3.1-3.3. Умножение только сложениями/вычитаниями:")
    for x in (7, -3, 0):
        print(f"  x={x:>3}: mul12={mul12(x):>5}, "
              f"times16={times16(x):>5}, mul15={mul15(x):>5}")

    print("\n3.4. naive_mul после исправления:")
    print(f"  naive_mul(13, 7) = {naive_mul(13, 7)}")
    print(f"  naive_mul(-13, 7) = {naive_mul(-13, 7)}")

    print("\n3.5-3.6. fast_mul и fast_pow:")
    print(f"  fast_mul(1234, 5678) = {fast_mul(1234, 5678)}")
    print(f"  fast_pow(2, 20) = {fast_pow(2, 20)}")

    print("\n3.7-3.8. mul16 и mul16k:")
    a, b = 65000, 12345
    print(f"  {a} * {b} = {a * b}")
    print(f"  mul16({a}, {b}) = {mul16(a, b)}")
    print(f"  mul16k({a}, {b}) = {mul16k(a, b)}")

    # Примеры генерации программ:
    fast_mul_gen(12)
    fast_mul_gen(16)
    fast_mul_gen(15)
    fast_pow_gen(10)

    print("\nПочему для 15 генерируется больше операций, чем в 3.3?")
    print("  Общий генератор не ищет вычитания и специальные тождества:")
    print("  он всегда строит x, 2x, 4x, 8x, ... и складывает нужные степени.")
    print("  Для 15 это 3 удвоения и 3 сложения (6 операций), тогда как")
    print("  в 3.3 удалось обойтись 3 сложениями и 2 вычитаниями.")

    print()
    test_all()


if __name__ == "__main__":
    main()

