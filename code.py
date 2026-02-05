def read_graph(filename):
    with open(filename, "r") as file:
        v, e = map(int, file.readline().split())

        graph = {i: [] for i in range(v)}

        for _ in range(e):
            u, v = map(int, file.readline().split())
            graph[u].append(v)
            graph[v].append(u)   # Undirected graph

    return graph
def dfs_recursive(graph, start, visited, order):
    visited[start] = True
    order.append(start)

    for neighbor in graph[start]:
        if not visited[neighbor]:
            dfs_recursive(graph, neighbor, visited, order)
def dfs_stack(graph, start):
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.add(node)
            order.append(node)

            # reverse to keep order similar to recursive
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return order

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    order = []

    visited.add(start)

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
def count_connected_components(graph):
    visited = [False] * len(graph)
    components = 0

    for vertex in graph:
        if not visited[vertex]:
            order = []
            dfs_recursive(graph, vertex, visited, order)
            components += 1

    return components
graph = read_graph("graph.txt")

start_vertex = 0

# DFS Recursive
visited = [False] * len(graph)
dfs_rec_order = []
dfs_recursive(graph, start_vertex, visited, dfs_rec_order)

# DFS Stack
dfs_stack_order = dfs_stack(graph, start_vertex)

# BFS
bfs_order = bfs(graph, start_vertex)

# Connected Components
components = count_connected_components(graph)

print("Adjacency List:")
for v in graph:
    print(v, "->", graph[v])

print("\nDFS Recursive Order:", dfs_rec_order)
print("DFS Using Stack Order:", dfs_stack_order)
print("BFS Order:", bfs_order)
print("\nNumber of Connected Components:", components)
