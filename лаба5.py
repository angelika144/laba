from collections import deque
import heapq

metro_graph = {
    "Адмиралтейская": {"Садовая": 5},
    "Садовая": {
        "Адмиралтейская": 5,
        "Сенная площадь": 1,
        "Спасская": 1,
        "Звенигородская": 5,
    },
    "Спасская": {"Достоевская": 2, "Садовая": 1, "Сенная площадь": 1},
    "Достоевская": {
        "Спасская": 2,
        "Владимирская": 1,
        "Площадь Александра Невского": 2,
    },
    "Владимирская": {
        "Достоевская": 1,
        "Площадь Восстания": 3,
        "Пушкинская": 3,
    },
    "Пушкинская": {
        "Владимирская": 3,
        "Технологический институт": 3,
        "Звенигородская": 1,
    },
    "Площадь Восстания": {"Маяковская": 1, "Владимирская": 3},
    "Сенная площадь": {
        "Садовая": 1,
        "Спасская": 1,
        "Невский проспект": 6,
        "Технологический институт": 6,
    },
    "Невский проспект": {"Сенная площадь": 6, "Гостиный двор": 1},
    "Технологический институт": {"Сенная площадь": 6, "Пушкинская": 3},
    "Гостиный двор": {"Невский проспект": 1, "Маяковская": 4},
    "Маяковская": {
        "Гостиный двор": 4,
        "Площадь Восстания": 1,
        "Площадь Александра Невского": 4,
    },
    "Площадь Александра Невского": {
        "Маяковская": 4,
        "Достоевская": 2,
        "Новочеркасская": 2,
    },
    "Новочеркасская": {"Площадь Александра Невского": 2, "Ладожская": 2},
    "Ладожская": {"Новочеркасская": 2, "Проспект Большевиков": 2},
    "Проспект Большевиков": {"Ладожская": 2},
    "Звенигородская": {"Пушкинская": 1, "Обводный канал": 5, "Садовая": 5},
    "Обводный канал": {"Звенигородская": 5},
}


def bfs_path(graph, start, end):
    if start not in graph or end not in graph:
        return None
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == end:
            return path
        for neighbor in graph.get(node, {}):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return None


def dfs_path(graph, start, end):
    if start not in graph or end not in graph:
        return None
    stack = [[start]]
    visited = set()
    while stack:
        path = stack.pop()
        node = path[-1]
        if node == end:
            return path
        if node not in visited:
            visited.add(node)
            for neighbor in reversed(list(graph.get(node, {}).keys())):
                if neighbor not in visited:
                    stack.append(path + [neighbor])
    return None


def dijkstra_path(graph, start, end):
    if start not in graph or end not in graph:
        return None
    queue = [(0, [start])]
    visited = set()
    while queue:
        cost, path = heapq.heappop(queue)
        node = path[-1]
        if node == end:
            return path
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph.get(node, {}).items():
                if neighbor not in visited:
                    heapq.heappush(queue, (cost + weight, path + [neighbor]))
    return None


def calculate_time(graph, path):
    return sum(graph[path[i]][path[i + 1]] for i in range(len(path) - 1))


def format_path(graph, path):
    if not path:
        return "Путь не найден"
    parts = [path[0]]
    for i in range(len(path) - 1):
        minutes = graph[path[i]][path[i + 1]]
        parts.append(f"({minutes} мин)->{path[i + 1]}")
    total_time = calculate_time(graph, path)
    return f"{'->'.join(parts)} | Затрачено времени: {total_time} мин."


if __name__ == "__main__":
    print("=== Программа поиска пути в метро Санкт-Петербурга ===")

    start_station = input("Введите станцию отправления: ").strip()
    end_station = input("Введите станцию назначения: ").strip()

    print("\nИщем путь...\n")

    if start_station not in metro_graph:
        print(f"Ошибка: Станции '{start_station}' нет на этой схеме.")
    elif end_station not in metro_graph:
        print(f"Ошибка: Станции '{end_station}' нет на этой схеме.")
    else:
        bfs_result = bfs_path(metro_graph, start_station, end_station)
        print("Результат BFS (Поиск в ширину - минимум перегонов):")
        print(format_path(metro_graph, bfs_result))
        print()

        dfs_result = dfs_path(metro_graph, start_station, end_station)
        print("Результат DFS (Поиск в глубину - первый найденный путь):")
        print(format_path(metro_graph, dfs_result))
        print()

        dijkstra_result = dijkstra_path(metro_graph, start_station, end_station)
        print("Результат Дейкстры (Самый быстрый путь по времени):")
        print(format_path(metro_graph, dijkstra_result))