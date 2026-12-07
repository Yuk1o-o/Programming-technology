"""Игрок для DandyBot.

Логика полностью находится в функции script и не использует глобальные
данные. На каждом ходу бот:

1. забирает золото, если стоит на нём;
2. сканирует карту через функцию check;
3. ищет ближайшее золото поиском в ширину;
4. делает первый шаг кратчайшего пути.

Другие игроки считаются препятствиями. А если путь перекрыт, бот пропускает
ход и на следующем тике пересчитывает маршрут.
"""


def script(check, x, y):
    # Золото под ногами забираем немедленно.
    if check("gold", x, y):
        return "take"

    # Карта в DandyBot не больше 28x25; берём диапазон с запасом.
    # Всё, что за пределами карты, функция check считает стеной.
    min_x, max_x = -1, 35
    min_y, max_y = -1, 30

    walls = set()
    golds = set()
    players = set()

    for ny in range(min_y, max_y + 1):
        for nx in range(min_x, max_x + 1):
            if check("wall", nx, ny):
                walls.add((nx, ny))
                continue
            if check("gold", nx, ny):
                golds.add((nx, ny))
            if check("player", nx, ny) and (nx, ny) != (x, y):
                players.add((nx, ny))

    if not golds:
        return "pass"

    # Поиск в ширину до ближайшего золота.
    directions = (
        ("up", 0, -1),
        ("down", 0, 1),
        ("left", -1, 0),
        ("right", 1, 0),
    )

    start = (x, y)
    queue = [start]
    head = 0
    visited = {start}
    first_step = {start: None}
    target = None

    while head < len(queue):
        current = queue[head]
        head += 1
        if current in golds and current != start:
            target = current
            break

        cx, cy = current
        for name, dx, dy in directions:
            neighbour = (cx + dx, cy + dy)
            if neighbour in visited:
                continue
            if neighbour in walls or neighbour in players:
                continue

            visited.add(neighbour)
            if current == start:
                first_step[neighbour] = name
            else:
                first_step[neighbour] = first_step[current]
            queue.append(neighbour)

    if target is None:
        # Все пути к золоту временно перекрыты другими игроками.
        return "pass"

    return first_step[target]
