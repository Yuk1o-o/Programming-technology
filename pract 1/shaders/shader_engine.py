"""Небольшой движок для пиксельных и SDF-шейдеров.

Повторяет функцию draw из задания, но дополнительно умеет:
  * сохранять изображение в PNG без сторонних библиотек;
  * строить изображение параллельно в нескольких процессах;
  * показывать статичную картинку и анимацию в окне Tkinter.

Шейдер — это функция shader(x, y), возвращающая три компонента цвета
в диапазоне [0, 1]. Координаты x и y также лежат в диапазоне [0, 1).
"""

import math
import multiprocessing
import os
import struct
import zlib


# ---------------------------------------------------------------------------
# Рендеринг
# ---------------------------------------------------------------------------

def render(shader, width, height):
    """Возвращает RGB-байты изображения (по три байта на пиксель)."""
    image = bytearray(width * height * 3)
    for y in range(height):
        for x in range(width):
            pos = (width * y + x) * 3
            color = shader(x / width, y / height)
            image[pos] = max(0, min(int(color[0] * 255), 255))
            image[pos + 1] = max(0, min(int(color[1] * 255), 255))
            image[pos + 2] = max(0, min(int(color[2] * 255), 255))
    return bytes(image)


def draw(shader, width, height):
    """Совместимая с заданием функция: возвращает PPM-файл в виде bytes."""
    header = bytes(f"P6\n{width} {height}\n255\n", "ascii")
    return header + render(shader, width, height)


# ---------------------------------------------------------------------------
# Сохранение PNG (только стандартная библиотека)
# ---------------------------------------------------------------------------

def _png_chunk(tag, data):
    checksum = zlib.crc32(tag + data) & 0xFFFFFFFF
    return (
        struct.pack(">I", len(data))
        + tag
        + data
        + struct.pack(">I", checksum)
    )


def save_png(filename, width, height, rgb):
    """Записывает RGB-байты в корректный PNG-файл."""
    raw = bytearray()
    stride = width * 3
    for y in range(height):
        raw.append(0)  # фильтр None
        raw.extend(rgb[y * stride:(y + 1) * stride])

    png = bytearray(b"\x89PNG\r\n\x1a\n")
    png.extend(_png_chunk(b"IHDR", struct.pack(
        ">IIBBBBB", width, height, 8, 2, 0, 0, 0)))
    png.extend(_png_chunk(b"IDAT", zlib.compress(bytes(raw), 9)))
    png.extend(_png_chunk(b"IEND", b""))

    directory = os.path.dirname(os.path.abspath(filename))
    os.makedirs(directory, exist_ok=True)
    with open(filename, "wb") as file:
        file.write(png)


def render_to_file(shader, filename, width=512, height=512):
    """Рендерит шейдер и сохраняет результат в PNG."""
    rgb = render(shader, width, height)
    save_png(filename, width, height, rgb)
    return filename


# ---------------------------------------------------------------------------
# Параллельный рендеринг (для задания 4.7)
# ---------------------------------------------------------------------------

def _render_rows(args):
    shader, width, height, row_start, row_end = args
    out = bytearray()
    for y in range(row_start, row_end):
        for x in range(width):
            color = shader(x / width, y / height)
            out.append(max(0, min(int(color[0] * 255), 255)))
            out.append(max(0, min(int(color[1] * 255), 255)))
            out.append(max(0, min(int(color[2] * 255), 255)))
    return bytes(out)


def render_parallel(shader, width, height, processes=None):
    """Строит изображение, распределяя строки между процессами.

    Внимание: на Windows используется spawn, поэтому функция должна
    вызываться только из-под защиты if __name__ == "__main__".
    """
    processes = processes or os.cpu_count() or 1
    rows_per_process = max(1, math.ceil(height / processes))
    chunks = []
    for start in range(0, height, rows_per_process):
        end = min(height, start + rows_per_process)
        chunks.append((shader, width, height, start, end))

    context = multiprocessing.get_context("spawn")
    with context.Pool(processes=min(processes, len(chunks))) as pool:
        parts = pool.map(_render_rows, chunks)
    return b"".join(parts)


# ---------------------------------------------------------------------------
# Показ в Tkinter (необязательно; нужен графический дисплей)
# ---------------------------------------------------------------------------

def show(shader, width=256, height=256, scale=2):
    """Показывает статичное изображение в окне Tkinter."""
    import tkinter as tk

    root = tk.Tk()
    root.title("Python shader")
    label = tk.Label(root, borderwidth=0)
    label.pack()
    photo = tk.PhotoImage(data=draw(shader, width, height))
    if scale != 1:
        photo = photo.zoom(scale, scale)
    label.config(image=photo)
    label.image = photo  # защита от сборщика мусора
    root.mainloop()


def animate(shader_t, width=256, height=256, scale=2, fps=20):
    """Анимация: shader_t(x, y, t) вызывается для каждого кадра.

    Tkinter не предназначен для высокой производительности, поэтому
    разрешение по умолчанию небольшое (256x256).
    """
    import tkinter as tk
    import time

    root = tk.Tk()
    root.title("Python shader: анимация (Esc — выход)")
    label = tk.Label(root, borderwidth=0)
    label.pack()
    label.image = None
    start = time.time()

    def frame():
        t = time.time() - start
        photo = tk.PhotoImage(data=draw(
            lambda x, y: shader_t(x, y, t), width, height))
        if scale != 1:
            photo = photo.zoom(scale, scale)
        label.config(image=photo)
        label.image = photo
        root.after(max(1, int(1000 / fps)), frame)

    root.bind("<Escape>", lambda event: root.destroy())
    root.after(0, frame)
    root.mainloop()
