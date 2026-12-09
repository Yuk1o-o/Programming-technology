# Лабораторная работа
# Студент: Кормилицин Илья ОКБП 401итмп
# Дисциплина: Технология программирования
# Вариант: базовый (30 заданий)


# 1. Преобразование элементов списка
def convert_types(data):
    result = []
    for item in data:
        if isinstance(item, bool):
            result.append(str(item))
        elif isinstance(item, (int, float)):
            result.append(str(item))
        elif isinstance(item, str):
            try:
                result.append(int(item))
            except ValueError:
                try:
                    result.append(float(item))
                except ValueError:
                    result.append(item)
        else:
            result.append(str(item))
    return result


# 2. Обмен значений без третьей переменной
def swap_values(a, b):
    a, b = b, a
    return (a, b)


# 3. Аналог bool() без bool()
def bool_transform(value):
    if value:
        return True
    else:
        return False


# 4. Составные операции
def compound_operations(a, b):
    results = []

    x = a
    x += b
    results.append(x)

    x = a
    x -= b
    results.append(x)

    x = a
    x *= b
    results.append(x)

    x = a
    x /= b
    results.append(x)

    x = a
    x //= b
    results.append(x)

    x = a
    x %= b
    results.append(x)

    x = a
    x **= b
    results.append(x)

    return results


# 5. Проверка типа по имени
def check_type(value, expected_type):
    return type(value).__name__ == expected_type


# 6. Логическое И без and
def logical_and(a, b, c):
    if a:
        if b:
            if c:
                return True
    return False


# 7. Логическое ИЛИ без or
def logical_or(a, b, c):
    if a:
        return True
    if b:
        return True
    if c:
        return True
    return False


# 8. Проверка попадания в диапазон
def is_between(value, low, high):
    if low <= value <= high:
        return True
    return False


# 9. Чётные числа от 1 до n
def print_even_numbers(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i)


# 10. Обратный отсчёт while
def countdown_while(n):
    while n >= 1:
        print(n)
        n -= 1


# 11. Пропуск кратных
def skip_multiples(n, multiple):
    for i in range(1, n + 1):
        if i % multiple == 0:
            continue
        print(i)


# 12. Цепочка if-elif-else
def if_elif_else_chain(x):
    if x > 0:
        return "positive"
    elif x < 0:
        return "negative"
    else:
        return "zero"


# 13. Модуль числа без abs()
def abs_value(x):
    if x < 0:
        return -x
    return x


# 14. Двоичное представление без bin()
def binary_representation(n):
    if n == 0:
        return "0"
    result = ""
    while n > 0:
        result = str(n % 2) + result
        n //= 2
    return result


# 15. Округление без round()
def custom_round(number, ndigits):
    multiplier = 10 ** ndigits
    temp = number * multiplier
    if temp >= 0:
        temp = int(temp + 0.5)
    else:
        temp = int(temp - 0.5)
    return temp / multiplier


# 16. Максимум и минимум без max/min
def find_max_min(numbers):
    max_value = numbers[0]
    min_value = numbers[0]
    for x in numbers:
        if x > max_value:
            max_value = x
        if x < min_value:
            min_value = x
    return (max_value, min_value)


# 17. Аналог all()
def all_true(iterable):
    for item in iterable:
        if not item:
            return False
    return True


# 18. Аналог any()
def any_true(iterable):
    for item in iterable:
        if item:
            return True
    return False


# 19. Аналог enumerate()
def custom_enumerate(sequence, start=0):
    result = []
    index = start
    for item in sequence:
        result.append((index, item))
        index += 1
    return result


# 20. Аналог filter()
def custom_filter(func, iterable):
    result = []
    for item in iterable:
        if func(item):
            result.append(item)
    return result


# 21. Аналог map()
def custom_map(func, iterable):
    result = []
    for item in iterable:
        result.append(func(item))
    return result


# 22. Аналог zip()
def custom_zip(list1, list2):
    result = []
    length = min(len(list1), len(list2))
    for i in range(length):
        result.append((list1[i], list2[i]))
    return result


# 23. Аналог reversed()
def custom_reversed(sequence):
    result = []
    i = len(sequence) - 1
    while i >= 0:
        result.append(sequence[i])
        i -= 1
    return result


# 24. Аналог sorted() — сортировка пузырьком
def custom_sorted(iterable, reverse=False):
    arr = list(iterable)
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    if reverse:
        arr = custom_reversed(arr)
    return arr


# 25. Сумма цифр числа
def sum_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# 26. Подсчёт гласных
def count_vowels(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


# 27. Возведение в степень без ** и pow()
def power(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result


# 28. Проверка на простое число
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 29. Факториал
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 30. Число Фибоначчи
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b



# Проверка работы функций
if __name__ == "__main__":
    print(convert_types([1, "2", "hello", 3.5]))
    print(swap_values(5, 10))
    print(bool_transform(5), bool_transform(0))
    print(compound_operations(10, 3))
    print(check_type(5, 'int'), check_type("5", 'int'))
    print(logical_and(True, 5, "x"), logical_and(True, 0, "x"))
    print(logical_or(0, "", False), logical_or(0, 5, False))
    print(is_between(5, 1, 10), is_between(15, 1, 10))
    print_even_numbers(10)
    countdown_while(5)
    skip_multiples(10, 3)
    print(if_elif_else_chain(5), if_elif_else_chain(-3), if_elif_else_chain(0))
    print(abs_value(-5), abs_value(3))
    print(binary_representation(10), binary_representation(0))
    print(custom_round(3.14159, 2), custom_round(2.5, 0))
    print(find_max_min([3, 7, 1, 9, 2]))
    print(all_true([1, 2, 3]), all_true([1, 0, 3]))
    print(any_true([0, "", False]), any_true([0, 5, False]))
    print(custom_enumerate(['a', 'b', 'c'], start=1))
    print(custom_filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]))
    print(custom_map(lambda x: x * 2, [1, 2, 3]))
    print(custom_zip([1, 2, 3], ['a', 'b', 'c']))
    print(custom_reversed([1, 2, 3, 4]))
    print(custom_sorted([3, 1, 4, 1, 5]))
    print(custom_sorted([3, 1, 4], reverse=True))
    print(sum_digits(1234), sum_digits(99))
    print(count_vowels("Hello World"), count_vowels("Python"))
    print(power(2, 5), power(3, 3))
    print(is_prime(17), is_prime(18))
    print(factorial(5), factorial(0))
    print(fibonacci(10), fibonacci(0), fibonacci(1))