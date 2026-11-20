def dijkstra(graph, start, finish):
    n = len(graph)

    if start < 0 or start >= n or finish < 0 or finish >= n:
        raise ValueError("Номер вершины находится вне графа")

    visited = [False] * n
    dist = [float("inf")] * n
    prev = [None] * n

    dist[start] = 0

    for _ in range(n):
        current = None

        for j in range(n):
            if not visited[j] and dist[j] != float("inf"):
                if current is None or dist[j] < dist[current]:
                    current = j

        if current is None:
            break

        visited[current] = True

        if current == finish:
            break

        for neighbor in range(n):
            weight = graph[current][neighbor]

            if weight == 0 or visited[neighbor]:
                continue

            new_dist = dist[current] + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = current

    if dist[finish] == float("inf"):
        return None, []

    path = []
    current = finish

    while current is not None:
        path.append(current)
        current = prev[current]

    path.reverse()

    return dist[finish], path

weighted_graph = [
    [0, 4, 0, 2, 9, 0, 0, 0],
    [4, 0, 3, 0, 0, 0, 0, 0],
    [0, 3, 0, 8, 0, 0, 4, 0],
    [2, 0, 8, 0, 0, 6, 0, 0],
    [9, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 6, 1, 0, 0, 3],
    [0, 0, 4, 0, 0, 0, 0, 2],
    [0, 0, 0, 0, 0, 3, 2, 0]
]
distance, path = dijkstra(weighted_graph, 0, 7)

print("Путь из 0 в 7:")
if path:
    print("Маршрут:", path)
    print("Длина пути:", distance)
else:
    print("Путь не существует")


print()

distance, path = dijkstra(weighted_graph, 2, 4)
print("Путь из 2 в 4:")
if path:
    print("Маршрут:", path)
    print("Длина пути:", distance)
else:
    print("Путь не существует")
