"""Практическое занятие №1. Задание 4. Пиксельные шейдеры.

Реализованы пункты 4.1-4.7. По умолчанию скрипт рендерит все картинки в
папку images. Дополнительно:
    python task_04_shaders.py --show 4.2       # показать картинку в Tkinter
    python task_04_shaders.py --animate        # анимация из 4.7
    python task_04_shaders.py --parallel       # параллельный рендеринг
"""

import argparse
import math
import os

from shader_engine import (
    animate,
    render_parallel,
    render_to_file,
    save_png,
    show,
)


# ---------------------------------------------------------------------------
# 4.1. Чёрный квадрат
# ---------------------------------------------------------------------------

def shader_black_square(x, y):
    inside = 0.1 <= x < 0.9 and 0.1 <= y < 0.9
    color = 0.0 if inside else 1.0
    return color, color, color


# ---------------------------------------------------------------------------
# 4.2. Шар
# ---------------------------------------------------------------------------

def shader_sphere(x, y):
    """Закрашенный шар: зелёный сверху-слева, жёлтый в центре, красный снизу.

    Используется нормаль сферы и простое диффузное освещение. Ветвление
    нужно только для отсечения того, что находится вне шара.
    """
    radius = 0.4
    dx, dy = x - 0.5, y - 0.5
    distance = math.hypot(dx, dy)
    if distance >= radius:
        return 0.0, 0.0, 0.0

    nx, ny = dx / radius, dy / radius
    nz = math.sqrt(max(0.0, 1.0 - nx * nx - ny * ny))
    light = max(0.0, 0.6 * nz - 0.5 * nx - 0.5 * ny)
    shade = 0.25 + 0.95 * light

    # 0 — верхний левый край, 1 — нижний правый.
    t = max(0.0, min(1.0, (dx + dy) / (2.0 * radius) + 0.5))
    red = min(1.0, shade * (0.45 + 1.2 * t))
    green = min(1.0, shade * (1.45 - 1.1 * t))

    # Мягкая граница, чтобы край не был «рваным».
    edge = max(0.0, min(1.0, (radius - distance) / 0.012))
    return red * edge, green * edge, 0.0


# ---------------------------------------------------------------------------
# 4.3. Персонаж (Pac-Man)
# ---------------------------------------------------------------------------

def shader_pacman(x, y):
    dx, dy = x - 0.48, y - 0.5
    distance = math.hypot(dx, dy)
    body = distance < 0.33

    # Треугольный вырез рта справа от центра.
    mouth = x > 0.48 and abs(y - 0.5) < (x - 0.48) * 0.85

    # Глаз.
    eye = math.hypot(x - 0.60, y - 0.33) < 0.055

    if body and not mouth and not eye:
        return 1.0, 1.0, 0.0
    return 0.0, 0.0, 0.0


# ---------------------------------------------------------------------------
# 4.4-4.6. Шум
# ---------------------------------------------------------------------------

def noise(x, y):
    """Детерминированное псевдослучайное значение в [0, 1).

    Используется классическая хеш-функция на основе sin. Глобального
    состояния и модуля random нет, поэтому шейдер остаётся чистым.
    """
    value = math.sin(x * 127.1 + y * 311.7) * 43758.5453123
    return value - math.floor(value)


def smoothstep(t):
    """Плавная интерполяция: 3t^2 - 2t^3."""
    return t * t * (3.0 - 2.0 * t)


def val_noise(x, y):
    """Интерполяционный value noise по четырём углам решётки."""
    x0, y0 = math.floor(x), math.floor(y)
    fx, fy = x - x0, y - y0
    sx, sy = smoothstep(fx), smoothstep(fy)

    top_left = noise(x0, y0)
    top_right = noise(x0 + 1, y0)
    bottom_left = noise(x0, y0 + 1)
    bottom_right = noise(x0 + 1, y0 + 1)

    top = top_left + (top_right - top_left) * sx
    bottom = bottom_left + (bottom_right - bottom_left) * sx
    return top + (bottom - top) * sy


def fbm(x, y, octaves=5):
    """Фрактальный шум: несколько октав value noise."""
    total = 0.0
    amplitude = 0.5
    frequency = 1.0
    for _ in range(octaves):
        total += amplitude * val_noise(x * frequency, y * frequency)
        frequency *= 2.0
        amplitude *= 0.5
    return total


def shader_noise(x, y):
    """4.4. «Белый» шум: у каждого пикселя своё значение."""
    value = noise(x * 256.0, y * 256.0)
    return value, value, value


def shader_value_noise(x, y):
    """4.5. Сглаженный интерполяционный шум."""
    value = val_noise(x * 10.0, y * 10.0)
    return value, value, value


def shader_clouds(x, y):
    """4.6. Облака на основе фрактального шума."""
    cloud = fbm(x * 4.0, y * 4.0, octaves=5)

    # Плавный переход от синего неба к белым облакам.
    amount = max(0.0, min(1.0, (cloud - 0.42) / 0.30))
    amount = smoothstep(amount)

    sky_r = 0.25 + 0.15 * y
    sky_g = 0.55 + 0.20 * y
    sky_b = 0.95 - 0.10 * y

    red = sky_r + (1.0 - sky_r) * amount
    green = sky_g + (1.0 - sky_g) * amount
    blue = sky_b + (1.0 - sky_b) * amount
    return red, green, blue


# ---------------------------------------------------------------------------
# 4.7. Более производительная система: время и анимация
# ---------------------------------------------------------------------------

def shader_animated(x, y, t):
    """Анимированный шейдер: облака из 4.6 плывут во времени."""
    cloud = fbm(x * 4.0 + t * 0.25, y * 4.0 - t * 0.10, octaves=5)
    amount = smoothstep(max(0.0, min(1.0, (cloud - 0.42) / 0.30)))

    sky = (0.22, 0.52, 0.95)
    white = (1.0, 1.0, 1.0)
    return (
        sky[0] + (white[0] - sky[0]) * amount,
        sky[1] + (white[1] - sky[1]) * amount,
        sky[2] + (white[2] - sky[2]) * amount,
    )


SHADERS = {
    "4.1": ("black_square", shader_black_square),
    "4.2": ("sphere", shader_sphere),
    "4.3": ("pacman", shader_pacman),
    "4.4": ("noise", shader_noise),
    "4.5": ("value_noise", shader_value_noise),
    "4.6": ("clouds", shader_clouds),
}


def render_all(out_dir, size=512, parallel=False):
    os.makedirs(out_dir, exist_ok=True)
    for number, (name, shader) in SHADERS.items():
        filename = os.path.join(out_dir, f"{number.replace('.', '_')}_{name}.png")
        if parallel:
            rgb = render_parallel(shader, size, size)
            save_png(filename, size, size, rgb)
        else:
            render_to_file(shader, filename, size, size)
        print(f"  {number}: {filename}")

    # Кадр из анимации 4.7.
    frame = lambda x, y: shader_animated(x, y, 2.0)
    filename = os.path.join(out_dir, "4_7_animation_frame.png")
    render_to_file(frame, filename, size, size)
    print(f"  4.7: {filename}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="images", help="папка для PNG")
    parser.add_argument("--size", type=int, default=512, help="размер стороны")
    parser.add_argument("--parallel", action="store_true",
                        help="рендерить в несколько процессов (4.7)")
    parser.add_argument("--show", choices=sorted(SHADERS),
                        help="показать выбранный шейдер в Tkinter")
    parser.add_argument("--animate", action="store_true",
                        help="запустить анимацию 4.7")
    args = parser.parse_args()

    print("=" * 70)
    print("ПРАКТИЧЕСКОЕ ЗАНЯТИЕ №1. ЧАСТЬ 4. ПИКСЕЛЬНЫЕ ШЕЙДЕРЫ")
    print("=" * 70)

    if args.animate:
        print("Закройте окно или нажмите Esc для выхода.")
        animate(shader_animated)
        return

    if args.show:
        name, shader = SHADERS[args.show]
        print(f"Показ {args.show} ({name})...")
        show(shader)
        return

    print(f"Рендеринг в {os.path.abspath(args.out)}"
          f"{' (параллельно)' if args.parallel else ''}:")
    render_all(args.out, args.size, args.parallel)
    print("Готово.")


if __name__ == "__main__":
    main()
