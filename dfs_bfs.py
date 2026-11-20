from collections import deque

def dfs_vis(graph, v, vis, par, res):
    vis[v] = True
    res.append(v)

    for i in range(len(graph)):
        if graph[v][i] == 1 and vis[i] == False:
            par[i] = v
            dfs_vis(graph, i, vis, par, res)


def dfs(graph, start):
    n = len(graph)

    if start < 0 or start >= n:
        raise ValueError("Неверный номер начальной вершины")

    vis = [False] * n
    par = [-1] * n
    res = []

    dfs_vis(graph, start, vis, par, res)

    return res, par

def bfs(graph, start):
    n = len(graph)

    if start < 0 or start >= n:
        raise ValueError("Неверный номер начальной вершины")

    vis = [False] * n
    par = [-1] * n
    res = []
    dis = [-1] * n

    queue = deque()
    queue.append(start)

    vis[start] = True
    dis[start] = 0

    while queue:
        v = queue.popleft()
        res.append(v)

        for i in range(n):
            if graph[v][i] == 1 and vis[i] == False:
                vis[i] = True
                dis[i] = dis[v] + 1
                par[i] = v
                queue.append(i)

    return res, dis, par

def shortest_path_bfs(graph, start, finish):
    n = len(graph)

    if start < 0 or start >= n or finish < 0 or finish >= n:
        raise ValueError("Неверный номер вершины")

    vis = [False] * n
    par = [-1] * n

    queue = deque()
    queue.append(start)
    vis[start] = True

    while queue:
        v = queue.popleft()

        if v == finish:
            break

        for i in range(n):
            if graph[v][i] == 1 and vis[i] == False:
                vis[i] = True
                par[i] = v
                queue.append(i)

    if vis[finish] == False:
        return [], -1

    path = []
    current = finish

    while current != -1:
        path.append(current)
        current = par[current]

    path.reverse()

    return path, len(path) - 1

def dijkstra(graph, start, finish):
    n = len(graph)

    dist = [float("inf")] * n
    vis = [False] * n
    par = [-1] * n

    dist[start] = 0

    for _ in range(n):
        v = -1

        for i in range(n):
            if vis[i] == False and dist[i] != float("inf"):
                if v == -1 or dist[i] < dist[v]:
                    v = i

        if v == -1:
            break

        vis[v] = True

        for i in range(n):
            if graph[v][i] == 1 and vis[i] == False:
                new_dist = dist[v] + 1

                if new_dist < dist[i]:
                    dist[i] = new_dist
                    par[i] = v

    if dist[finish] == float("inf"):
        return -1

    return dist[finish]

graph = [
    [0, 1, 0, 1, 1, 0, 0, 0],
    [1, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 0, 1, 0],
    [1, 0, 1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1, 0, 0, 1],
    [0, 0, 1, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 1, 1, 0]
]

print("DFS от вершины 0:")
print(dfs(graph, 0)[0])

print("DFS от вершины 4:")
print(dfs(graph, 4)[0])

print()
print("BFS от вершины 0:")
print(bfs(graph, 0)[0])

print("BFS от вершины 4:")
print(bfs(graph, 4)[0])

print()
pairs = [(0, 7), (1, 5), (2, 4)]

for start, finish in pairs:
    path, edges = shortest_path_bfs(graph, start, finish)
    dijkstra_dist = dijkstra(graph, start, finish)

    print("Пара вершин:", (start, finish))
    print("Маршрут BFS:", path)
    print("Количество ребер:", edges)
    print("Расстояние Дейкстры:", dijkstra_dist)
    print()
