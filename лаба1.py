import math
import random
import time

COUNT, SEED, FIRST_ID, ID_STEP = 1_000_000, 2026, 100, 2
LINEAR_REPEATS, FAST_REPEATS, PREVIEW, US = 100, 10_000, 3, 1_000_000
NAMES = ["Кабель", "Мышь", "Монитор", "Ноутбук", "Клавиатура", "Наушники",
         "Зарядное устройство", "Смартфон", "Планшет", "Веб-камера"]
LABELS = ("Начало", "Середина", "Конец", "Случайный", "Отсутствующий")


def generate_products():
    random.seed(SEED)
    return [{"id": FIRST_ID + ID_STEP * i, "name": f"{random.choice(NAMES)} {i + 1}"}
            for i in range(COUNT)]


def linear_search(products, target_id):
    for i, product in enumerate(products):
        if product["id"] == target_id:
            return i
    return -1


def binary_search(products, target_id, left=0, right=None):
    if right is None:
        right = len(products) - 1
    while left <= right:
        middle = (left + right) // 2
        current = products[middle]["id"]
        if current == target_id:
            return middle
        if current < target_id:
            left = middle + 1
        else:
            right = middle - 1
    return -1


def exponential_search(products, target_id):
    size = len(products)
    if not size:
        return -1
    if products[0]["id"] == target_id:
        return 0
    bound = 1
    while bound < size and products[bound]["id"] < target_id:
        bound *= 2
    return binary_search(products, target_id, bound // 2, min(bound, size - 1))


def jump_search(products, target_id):
    size = len(products)
    if not size:
        return -1
    step = max(1, math.isqrt(size))
    left, right = 0, min(step, size)
    while products[right - 1]["id"] < target_id:
        left = right
        if left >= size:
            return -1
        right = min(right + step, size)
    for i in range(left, right):
        current = products[i]["id"]
        if current == target_id:
            return i
        if current > target_id:
            break
    return -1


ALGORITHMS = [("Линейный", linear_search), ("Бинарный", binary_search),
              ("Экспоненциальный", exponential_search), ("Прыжковый", jump_search)]


def prepare_cases(products):
    if len(products) < 4:
        raise ValueError("Для пяти случаев нужны хотя бы четыре товара.")
    random.seed(SEED)
    middle = len(products) // 2
    index = random.randrange(1, len(products) - 1)
    while index == middle:
        index = random.randrange(1, len(products) - 1)
    indexes = (0, middle, len(products) - 1, index)
    cases = [(label, products[i]["id"], i)
             for label, i in zip(LABELS[:4], indexes)]
    return cases + [("Отсутствующий", products[-1]["id"] + 1, -1)]


def benchmark(products, cases):
    rows, total = [], len(ALGORITHMS) * len(cases)
    for name, search in ALGORITHMS:
        for label, target_id, expected in cases:
            repeats = LINEAR_REPEATS if search is linear_search and expected else FAST_REPEATS
            start = time.perf_counter()
            for _ in range(repeats):
                result = search(products, target_id)
            microseconds = (time.perf_counter() - start) / repeats * US
            rows.append((name, label, target_id, result, microseconds))
    return rows


def print_results(rows, cases):
    print(f"| {'Алгоритм':<18} | {'Тест':<14} | {'ID':>7} | {'Индекс':>6} | "
          f"{'Результат':<9} | {'Время, мкс':>13} |")
    print("|" + "|".join("-" * n for n in (20, 16, 9, 8, 11, 15)) + "|")
    for name, label, target_id, result, microseconds in rows:
        print(f"| {name:<18} | {label:<14} | {target_id:>7} | {result:>6} | "
              f"{'найден' if result >= 0 else 'не найден':<9} | {microseconds:>13.3f} |")
    print("\nСВОДНАЯ ТАБЛИЦА · среднее время, мкс")
    print(f"\n| {'Алгоритм':<18} | " + " | ".join(f"{c[0]:>13}" for c in cases) + " |")
    print("|" + "-" * 20 + "|" + ("-" * 15 + "|") * len(cases))
    for name, _ in ALGORITHMS:
        times = [f"{r[4]:>13.3f}" for r in rows if r[0] == name]
        print(f"| {name:<18} | " + " | ".join(times) + " |")


def main():
    products = generate_products()
    cases = prepare_cases(products)

    print(f"\nДАННЫЕ · {len(products):,} товаров · seed {SEED}".replace(",", " "))
    print("ID отсортированы и уникальны. Сложность: O(n), O(log n), O(log n), O(sqrt(n)).")

    for title, sample in (("Первые товары", products[:PREVIEW]),
                          ("Последние товары", products[-PREVIEW:])):
        print(f"\n{title}:")
        for p in sample:
            print(f"  {p['id']:>7}  {p['name']}")

    print("\nТЕСТОВЫЕ СЛУЧАИ")
    for label, target_id, expected in cases:
        print(f"  {label:<14} ID {target_id:>7}  индекс {expected:>6}")

    print("\nВыполняются измерения...", flush=True)
    rows = benchmark(products, cases)
    print(f"\nВсе {len(rows)} измерений завершены.\n")
    print("ПОДРОБНЫЕ РЕЗУЛЬТАТЫ · среднее время, мкс\n")
    print_results(rows, cases)

    print(f"\nПовторы: линейный — {LINEAR_REPEATS} (начало — {FAST_REPEATS}); остальные — {FAST_REPEATS}.")
    print("\nВЫВОДЫ ПО ТЕКУЩЕМУ ЗАПУСКУ")
    for label, *_ in cases:
        group = sorted((r for r in rows if r[1] == label), key=lambda r: r[4])
        fastest, slowest = group[0], group[-1]
        print(f"  {label:<14}: {fastest[0].lower()} — {fastest[4]:.3f} мкс; "
              f"{slowest[0].lower()} — {slowest[4]:.3f} мкс; "
              f"разница {slowest[4] / fastest[4]:.1f} раза.")

    linear = {r[1]: r[4] for r in rows if r[0] == "Линейный"}
    print(f"Линейный: начало {linear['Начало']:.3f} мкс; конец {linear['Конец']:.3f} мкс; "
          f"отсутствующий ID {linear['Отсутствующий']:.3f} мкс.")
    print("Бинарный, экспоненциальный и прыжковый используют отсортированный список; "
          "экспоненциальный затем применяет бинарный, а прыжковый — блочный поиск.")
    print("Результаты зависят от компьютера и относятся к текущему запуску.")
    print(f"\nЛабораторная работа выполнена успешно. Результатов: {len(rows)}.")
    try:
        input("\nНажмите Enter для выхода...")
    except EOFError:
        pass


if __name__ == "__main__":
    main()