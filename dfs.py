# Базовый dfs
def dfs_base(graph, used, v):
    used[v] = 1
    for u in graph[v]:
        if used[u] == 0:
            dfs_base(graph, used, u)
            
# Циклы dfs
def dfs_cycle(graph, used, v, parent, p):
    used[v] = 1
    parent[v] = p
    for u in graph[v]:
        if used[u] == 0:
            dfs_cycle(graph, used, u, parent, v)
        if u != p and used[u] == 1:
            # Цикл
            print("Цикл")

# Ориентированный dfs
def dfs_turn(graph, used, v):
    used[v] = 1
    for u in graph[v]:
        if used[u] == 0:
            dfs_turn(graph, used, u)
    used[v] = 2
    
# TopSort
def TopSort(graph, used, v, ans):
    used[v] = 1
    for u in graph[v]:
        if used[u] == 0:
            TopSort(graph, used, u, ans)
    ans.append(v)