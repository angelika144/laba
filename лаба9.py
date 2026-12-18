import heapq

def activity_selection(activities):
    activities_sorted = sorted(activities, key=lambda x: x[1])
    selected = []
    last_end = float('-inf')

    for start, end in activities_sorted:
        if start >= last_end:
            selected.append((start, end))
            last_end = end

    return selected


def min_cost_cables(cables):
    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        steps.append((a, b, cost))
        heapq.heappush(heap, cost)

    return total_cost, steps


def place_towers(cities, radius):
    cities_sorted = sorted(cities)
    towers = []
    i, n = 0, len(cities_sorted)

    while i < n:
        position = cities_sorted[i] + radius
        towers.append(position)
        while i < n and cities_sorted[i] <= position + radius:
            i += 1

    return towers


def main():
    print("=" * 10)
    print("ЗАДАЧА A — Выбор активностей")
    print("=" * 10)
    activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 8), (5, 9),
                  (6, 10), (8, 11), (8, 12), (2, 13), (12, 14)]
    selected = activity_selection(activities)
    print(f"Вход: {activities}")
    print(f"Выбрано активностей: {len(selected)}")
    print(f"Список: {selected}\n")

    print("=" * 10)
    print("ЗАДАЧА C — Соединение кабелей")
    print("=" * 10)
    cables = [4, 3, 2, 6]
    total, steps = min_cost_cables(cables)
    print(f"Вход: {cables}")
    print("Шаги соединения:")
    for a, b, c in steps:
        print(f"  {a} + {b} = {c}")
    print(f"Минимальная общая стоимость: {total}\n")

    print("=" * 10)
    print("ЗАДАЧА D — Размещение вышек связи")
    print("=" * 10)
    cities = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    radius = 2
    towers = place_towers(cities, radius)
    print(f"Города: {cities}")
    print(f"Радиус: {radius}")
    print(f"Минимальное количество вышек: {len(towers)}")
    print(f"Позиции вышек: {towers}")

    ok = all(any(abs(city - t) <= radius for t in towers) for city in cities)
    print(f"Все города покрыты: {'✓' if ok else '✗'}")


if __name__ == "__main__":
    main()