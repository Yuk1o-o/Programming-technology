# Лабораторная работа №5
# Студент: Кормилицин Илья ОКБП 401итмп
# Тема: Масштабирование блокчейн-технологий
# Практикум по Python: 15 заданий

import hashlib
import random


# 1. Пропускная способность записи
def tps_per_hour(networks):
    for name, tps in networks.items():
        print(f"{name}: {tps * 3600:,} транзакций/час")
    leader = max(networks, key=networks.get)
    print(f"Лидер: {leader}")


# 2. Соотношение операций чтения к записи
def read_write_ratio(writes, min_ratio=100, max_ratio=10000):
    print(f"Записей в секунду: {writes:,}")
    print(f"Минимум чтений/с: {writes * min_ratio:,}")
    print(f"Максимум чтений/с: {writes * max_ratio:,}")
    return (writes * min_ratio, writes * max_ratio)


# 3. Простейший блокчейн
class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self.calc_hash()

    def calc_hash(self):
        s = str(self.index) + str(self.data) + self.prev_hash
        return hashlib.sha256(s.encode()).hexdigest()


def build_chain():
    chain = []
    genesis = Block(0, "genesis", "0")
    chain.append(genesis)
    for i in range(1, 3):
        prev = chain[-1].hash
        block = Block(i, f"block{i}", prev)
        chain.append(block)
    for b in chain:
        print(f"Блок {b.index}: hash={b.hash[:16]}... prev={b.prev_hash[:16]}...")


# 4. Хеширование SHA-256
def sha256_hash(s):
    return hashlib.sha256(s.encode()).hexdigest()


# 5. Proof-of-Work (майнинг)
def mine(data, difficulty):
    prefix = "0" * difficulty
    nonce = 0
    while True:
        h = hashlib.sha256((data + str(nonce)).encode()).hexdigest()
        if h.startswith(prefix):
            return nonce, h
        nonce += 1


# 6. Корень дерева Меркла
def merkle_root(transactions):
    level = [hashlib.sha256(t.encode()).hexdigest() for t in transactions]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        new_level = []
        for i in range(0, len(level), 2):
            pair = level[i] + level[i + 1]
            new_level.append(hashlib.sha256(pair.encode()).hexdigest())
        level = new_level
    return level[0]


# 7. Вероятность «Атаки 51%»
def attack_51(p):
    if p > 0.5:
        return f"Доля мощности {p:.0%}: УГРОЗА (атака 51%)"
    return f"Доля мощности {p:.0%}: безопасно"


# 8. Tangle (DAG)
def build_tangle(n=6):
    random.seed(42)
    confirms = []
    for i in range(n):
        if i < 2:
            confirms.append([])
            print(f"Транзакция {i} подтверждает: — (начальная)")
        else:
            pair = random.sample(range(i), 2)
            confirms.append(pair)
            print(f"Транзакция {i} подтверждает: {pair}")


# 9. Время подтверждения в IOTA
def iota_confirm_time(k, counts):
    for n in counts:
        t = k / n
        print(f"n={n:>4} транзакций -> время подтверждения = {t:.2f} усл.ед.")


# 10. Мини-индексатор
def index_address(transactions, addr):
    found = []
    balance = 0
    for tx in transactions:
        src, dst, amount = tx
        if src == addr:
            found.append(tx)
            balance -= amount
        if dst == addr:
            found.append(tx)
            balance += amount
    print(f"Транзакции {addr} ({len(found)}):")
    for src, dst, amount in found:
        print(f"  {src} -> {dst}: {amount}")
    print(f"Баланс {addr}: {balance}")


# 11. Статистика запросов по сабграфам
def subgraph_stats(log):
    d = {}
    for sg, cnt in log:
        d[sg] = d.get(sg, 0) + cnt
    for sg, cnt in d.items():
        print(f"{sg}: {cnt:,} запросов")
    print(f"Самый нагруженный: {max(d, key=d.get)}")
    print(f"Всего запросов: {sum(d.values()):,}")


# 12. Цифровая подпись (упрощённая модель)
def sign(message, private_key):
    return hashlib.sha256((message + private_key).encode()).hexdigest()


def verify(message, signature, private_key):
    return sign(message, private_key) == signature


# 13. Кубиты: число состояний
def qubit_states(n):
    quantum = 2 ** n
    classic = n
    print(f"{n:>3} кубит(ов): {quantum:,} состояний одновременно | классика: {classic} состояний")


# 14. Факторизация (алгоритм Шора, классическая часть)
def factorize(n):
    original = n
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    print(f"{original} = " + " x ".join(map(str, factors)))


# 15. Дорожная карта кубитов
def qubit_roadmap(generations):
    print(f"Поколения кубитов: {generations}")
    ratios = []
    for i in range(1, len(generations)):
        ratios.append(generations[i] / generations[i - 1])
    print(f"Коэффициенты роста: [{', '.join(f'{r:.2f}' for r in ratios)}]")
    avg = sum(ratios) / len(ratios)
    print(f"Средний темп роста: x{avg:.2f}")
    forecast = round(generations[-1] * avg)
    print(f"Прогноз следующего поколения: ~{forecast} кубитов")



if __name__ == "__main__":
    print("Задание 1")
    tps_per_hour({"Ethereum": 30, "Binance Smart Chain": 160, "Solana": 50000})

    print("\nЗадание 2")
    read_write_ratio(500)

    print("\nЗадание 3")
    build_chain()

    print("\nЗадание 4")
    print("SHA-256('blockchain') =")
    print(sha256_hash("blockchain"))

    print("\nЗадание 5")
    nonce, h = mine("block1", 4)
    print(f"difficulty=4, nonce={nonce}")
    print(f"hash={h}")

    print("\nЗадание 6")
    root = merkle_root(["tx1", "tx2", "tx3", "tx4"])
    print(f"Merkle root: {root}")

    print("\nЗадание 7")
    for p in (0.3, 0.51, 0.49, 0.6):
        print(attack_51(p))

    print("\nЗадание 8")
    build_tangle(6)

    print("\nЗадание 9")
    iota_confirm_time(1000, [10, 100, 1000])

    print("\nЗадание 10")
    txs = [
        ("Alice", "Bob", 50),
        ("Bob", "Alice", 20),
        ("Alice", "Carol", 10),
    ]
    index_address(txs, "Alice")

    print("\nЗадание 11")
    subgraph_stats([
        ("uniswap", 10000), ("aave", 5000), ("uniswap", 2500),
        ("compound", 4500), ("aave", 3500),
    ])

    print("\nЗадание 12")
    key = "secret"
    msg = "hello"
    sig = sign(msg, key)
    print(f"Подпись: {sig[:24]} ...")
    print(f"Проверка верной подписи: {verify(msg, sig, key)}")
    print(f"Проверка при подмене сообщения: {verify('hacked', sig, key)}")

    print("\nЗадание 13")
    for n in (1, 2, 8, 127):
        qubit_states(n)

    print("\nЗадание 14")
    for n in (15, 21, 91):
        factorize(n)

    print("\nЗадание 15")
    qubit_roadmap([127, 433, 1121])