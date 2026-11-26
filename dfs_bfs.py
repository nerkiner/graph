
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
        raise ValueError("Invalid start vertex")

    vis = [False] * n
    par = [-1] * n
    res = []

    dfs_vis(graph, start, vis, par, res)

    return res, par


def bfs(graph, start):
    n = len(graph)

    if start < 0 or start >= n:
        raise ValueError("Invalid start vertex")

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
        raise ValueError("Invalid vertex")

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

print("DFS from vertex 0:")
print(dfs(graph, 0)[0])

print("DFS from vertex 4:")
print(dfs(graph, 4)[0])

print()

print("BFS from vertex 0:")
print(bfs(graph, 0)[0])

print("BFS from vertex 4:")
print(bfs(graph, 4)[0])

print()

pairs = [(0, 7), (1, 5), (2, 4)]

for start, finish in pairs:
    path, edges = shortest_path_bfs(graph, start, finish)

    print("Vertex pair:", (start, finish))
    print("Shortest path:", path)
    print("Number of edges:", edges)
    print()
