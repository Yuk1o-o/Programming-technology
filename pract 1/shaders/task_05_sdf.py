"""Практическое занятие №1. Задание 5. SDF-шейдеры.

SDF (Signed Distance Function) возвращает расстояние от точки до границы
фигуры: положительное снаружи, отрицательное внутри.

Запуск:
    python task_05_sdf.py               # отрисовать 5.1-5.5 в images
    python task_05_sdf.py --show 5.4    # показать картинку в Tkinter
"""

import argparse
import math
import os

from shader_engine import render_to_file, show


# ---------------------------------------------------------------------------
# 5.1-5.3. Примитивы и операции CSG
# ---------------------------------------------------------------------------

def circle(x, y, radius):
    """SDF круга радиуса radius с центром в начале координат."""
    return math.hypot(x, y) - radius


def box(x, y, size):
    """SDF квадрата [-size, size] x [-size, size]."""
    qx = abs(x) - size
    qy = abs(y) - size
    outside = math.hypot(max(qx, 0.0), max(qy, 0.0))
    inside = min(max(qx, qy), 0.0)
    return outside + inside


def rectangle(x, y, half_width, half_height):
    """SDF прямоугольника с разными полуосями (пригодится в 5.5)."""
    qx = abs(x) - half_width
    qy = abs(y) - half_height
    outside = math.hypot(max(qx, 0.0), max(qy, 0.0))
    inside = min(max(qx, qy), 0.0)
    return outside + inside


def union(a, b):
    """Объединение двух фигур."""
    return min(a, b)


def intersect(a, b):
    """Пересечение двух фигур."""
    return max(a, b)


def difference(a, b):
    """Разность: из фигуры a вычитается фигура b."""
    return max(a, -b)


# ---------------------------------------------------------------------------
# Демонстрационные функции из задания
# ---------------------------------------------------------------------------

def sdf_circle_demo(x, y):
    return circle(x, y, 0.45)


def sdf_box_demo(x, y):
    return box(x, y, 0.4)


def sdf_difference_demo(x, y):
    return difference(box(x, y, 0.4), circle(x, y, 0.3))


# ---------------------------------------------------------------------------
# 5.4. Голова медвежонка: большой круг и два уха
# ---------------------------------------------------------------------------

def sdf_bear(x, y):
    """Голова и два уха.

    Координаты подобраны по эталонной картинке: голова радиуса 0.30 в центре,
    уши радиуса 0.148 сверху слева и справа.
    """
    head = circle(x, y, 0.301)
    left_ear = circle(x + 0.203, y + 0.201, 0.148)
    right_ear = circle(x - 0.197, y + 0.201, 0.148)
    return union(head, union(left_ear, right_ear))


# ---------------------------------------------------------------------------
# 5.5. Буква P
# ---------------------------------------------------------------------------

def sdf_letter_p(x, y):
    """Буква P: стойка, круглая чаша и круглое отверстие.

    Стойка — прямоугольник, чаша — круг, отверстие вычитается через
    difference. Все координаты заданы относительно центра изображения.
    """
    stem = rectangle(x + 0.136, y - 0.0125, 0.091, 0.4055)
    bowl = circle(x - 0.057, y + 0.145, 0.239)
    hole = circle(x - 0.052, y + 0.148, 0.095)
    return difference(union(stem, bowl), hole)


# ---------------------------------------------------------------------------
# Визуализация
# ---------------------------------------------------------------------------

def make_shader(sdf_func):
    """Превращает SDF в цветной шейдер из задания."""
    def shader(x, y):
        d = sdf_func(x - 0.5, y - 0.5)
        # Снаружи красный, внутри зелёный; |d|*3 даёт градиент.
        return (1.0 if d > 0.0 else 0.0), abs(d) * 3.0, 0.0
    return shader


SDF_CASES = {
    "5.1": ("circle", sdf_circle_demo),
    "5.2": ("box", sdf_box_demo),
    "5.3": ("difference", sdf_difference_demo),
    "5.4": ("bear", sdf_bear),
    "5.5": ("letter_p", sdf_letter_p),
}


def render_all(out_dir, size=512):
    os.makedirs(out_dir, exist_ok=True)
    for number, (name, sdf_func) in SDF_CASES.items():
        filename = os.path.join(
            out_dir, f"{number.replace('.', '_')}_{name}.png")
        render_to_file(make_shader(sdf_func), filename, size, size)
        print(f"  {number}: {filename}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="images", help="папка для PNG")
    parser.add_argument("--size", type=int, default=512, help="размер стороны")
    parser.add_argument("--show", choices=sorted(SDF_CASES),
                        help="показать выбранную фигуру в Tkinter")
    args = parser.parse_args()

    print("=" * 70)
    print("ПРАКТИЧЕСКОЕ ЗАНЯТИЕ №1. ЧАСТЬ 5. SDF-ШЕЙДЕРЫ")
    print("=" * 70)

    if args.show:
        name, sdf_func = SDF_CASES[args.show]
        print(f"Показ {args.show} ({name})...")
        show(make_shader(sdf_func))
        return

    print(f"Рендеринг в {os.path.abspath(args.out)}:")
    render_all(args.out, args.size)
    print("Готово.")


if __name__ == "__main__":
    main()
