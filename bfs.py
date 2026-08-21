from collections import deque

# Базовый bfs
def bfs(graph, used, start, v):
    dist = [float("inf") for i in range(len(used))]
    q = deque()
    q.append(start)
    dist[start] = 0
    used[start] = 1
    
    while q:
        v = q.popleft()
        for u in graph[v]:
            if not used[u]:
                used[u] = 1
                dist[u] = dist[v] + 1
                q.append(u)
    
    return dist