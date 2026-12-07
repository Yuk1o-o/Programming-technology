"""Запуск всех частей практического занятия №1.

Скрипт последовательно запускает задания 1-3 (самопроверки и демонстрации)
и рендерит картинки для заданий 4-5 в папку shaders/images.
"""

import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCRIPTS = [
    ("01_language", "task_01_language.py"),
    ("02_errors", "task_02_errors.py"),
    ("03_arithmetic", "task_03_arithmetic.py"),
    ("shaders", "task_04_shaders.py"),
    ("shaders", "task_05_sdf.py"),
]


def main():
    print(f"Рабочая папка: {HERE}\n", flush=True)
    for folder, script in SCRIPTS:
        workdir = HERE / folder
        print("=" * 70, flush=True)
        print(f"Запуск {folder}/{script}", flush=True)
        print("=" * 70, flush=True)
        subprocess.run(
            [sys.executable, str(workdir / script)],
            cwd=workdir,
            check=True,
        )
        print(flush=True)

    print("=" * 70)
    print("Все части 1-5 выполнены.")
    print("Для DandyBot:")
    print("  cd DandyBot")
    print("  python main.py")
    print("=" * 70)


if __name__ == "__main__":
    main()
