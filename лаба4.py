from collections import deque

metro_graph = {
    "Адмиралтейская": ["Садовая"],
    "Садовая": ["Адмиралтейская", "Сенная площадь", "Спасская"],
    "Спасская": ["Достоевская", "Садовая", "Сенная площадь"],
    "Достоевская": ["Спасская", "Владимирская"],
    "Владимирская": ["Достоевская", "Площадь Восстания", "Пушкинская", "Площадь Александра Невского"],
    "Пушкинская": ["Владимирская", "Технологический институт", "Звенигородская"],
    "Площадь Восстания": ["Маяковская", "Владимирская"],
    "Сенная площадь": ["Садовая", "Спасская", "Невский проспект", "Технологический институт"],
    "Невский проспект": ["Сенная площадь", "Гостиный двор"],
    "Технологический институт": ["Сенная площадь", "Пушкинская"],
    "Гостиный двор": ["Невский проспект", "Маяковская"],
    "Маяковская": ["Гостиный двор", "Площадь Восстания", "Площадь Александра Невского"],
    "Площадь Александра Невского": ["Маяковская", "Владимирская", "Новочеркасская"],
    "Новочеркасская": ["Площадь Александра Невского", "Ладожская"],
    "Ладожская": ["Новочеркасская", "Проспект Большевиков"],
    "Проспект Большевиков": ["Ладожская"],
    "Звенигородская": ["Пушкинская", "Обводный канал"],
    "Обводный канал": ["Звенигородская"]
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
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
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
            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    new_path = list(path)
                    new_path.append(neighbor)
                    stack.append(new_path)
    return None


def format_path(path):
    if not path:
        return "Путь не найден"
    return "->".join(path)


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
        print("Результат BFS (Поиск в ширину - самый короткий путь):")
        print(format_path(bfs_result))
        print()

        dfs_result = dfs_path(metro_graph, start_station, end_station)
        print("Результат DFS (Поиск в глубину - первый найденный путь):")
        print(format_path(dfs_result))