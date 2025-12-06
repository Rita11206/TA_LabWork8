import heapq
from collections import deque

graph_1 = {
    'A': ['B','C','D','E','F'],
    'B': ['A','C','D'],
    'C': ['A','B','D','F'],
    'D': ['A','B','C','E'],
    'E': ['A','D','F'],
    'F': ['A','C','E']
}

def adjacency_matrix(graph):
    nodes = sorted(graph.keys())
    m = []
    for u in nodes:
        row = []
        for v in nodes:
            row.append(1 if v in graph[u] else 0)
        m.append(row)
    return nodes, m

def incidence_matrix(graph):
    edges = []
    seen = set()
    for u in graph:
        for v in graph[u]:
            e = tuple(sorted((u,v)))
            if e not in seen:
                edges.append(e)
                seen.add(e)
    nodes = sorted(graph.keys())
    m = []
    for n in nodes:
        row = [(1 if n in e else 0) for e in edges]
        m.append(row)
    return nodes, edges, m

def bfs(graph,start):
    vis = []
    q = deque([start])
    while q:
        v = q.popleft()
        if v not in vis:
            vis.append(v)
            for n in sorted(graph[v]):
                if n not in vis:
                    q.append(n)
    return vis

def dfs(graph,start,vis=None):
    if vis is None: vis=[]
    vis.append(start)
    for n in sorted(graph[start]):
        if n not in vis:
            dfs(graph,n,vis)
    return vis

def all_paths(graph,start,end,path=None):
    if path is None: path=[]
    path = path+[start]
    if start==end: return [path]
    res=[]
    for n in graph[start]:
        if n not in path:
            res += all_paths(graph,n,end,path)
    return res

graph_2 = {
    'A': ['B','C','F'],
    'B': ['C','D'],
    'C': ['A','D','E'],
    'D': ['B','E'],
    'E': ['C','F'],
    'F': []
}

def kosaraju(graph):
    vis=set()
    order=[]
    def dfs1(v):
        vis.add(v)
        for n in graph[v]:
            if n not in vis:
                dfs1(n)
        order.append(v)
    for v in graph:
        if v not in vis: dfs1(v)

    rev={v:[] for v in graph}
    for u in graph:
        for v in graph[u]:
            rev[v].append(u)

    vis=set()
    comp=[]
    def dfs2(v,c):
        vis.add(v); c.append(v)
        for n in rev[v]:
            if n not in vis:
                dfs2(n,c)

    for v in reversed(order):
        if v not in vis:
            c=[]; dfs2(v,c); comp.append(sorted(c))
    return comp

graph_3 = {
    'A': {'B':6,'C':2,'F':1,'E':4},
    'B': {'C':5,'D':7,'F':2},
    'C': {'D':8,'F':1},
    'D': {'F':2,'E':9,'B':3},
    'E': {'F':5},
    'F': {}
}

def dijkstra(graph,start,end):
    pq=[(0,start,[start])]
    dist={v:float('inf') for v in graph}
    dist[start]=0
    vis=set()
    while pq:
        cost,v,path = heapq.heappop(pq)
        if v in vis: continue
        vis.add(v)
        if v==end: return cost,path
        for n,w in graph[v].items():
            if cost+w < dist[n]:
                dist[n]=cost+w
                heapq.heappush(pq,(cost+w,n,path+[n]))
    return float('inf'),[]

# Виведення
print("\nМатриця суміжності (Граф 1)")
nodes,m = adjacency_matrix(graph_1)
print("  "+" ".join(nodes))
for n,row in zip(nodes,m): print(n,row)

print("\nМатриця інцидентності (Граф 1)")
nodes,edges,m = incidence_matrix(graph_1)
print("    "+" ".join([f"{u}{v}" for u,v in edges]))
for n,row in zip(nodes,m): print(n,row)

print("\nBFS і DFS (Граф 1, старт A)")
print("BFS:", bfs(graph_1,'A'))
print("DFS:", dfs(graph_1,'A'))

print("\nЕйлер / Гамільтон (Граф 1)")
deg={v:len(graph_1[v]) for v in graph_1}
odd=[v for v in deg if deg[v]%2]
print("Непарні вершини:", odd)
print("Гамільтонів цикл: A-B-C-D-E-F-A (один з можливих)")

print("\nПрості шляхи A→F (Граф 1)")
paths=all_paths(graph_1,'A','F')
for p in paths[:10]: print(" → ".join(p))

print("\nДейкстра (Граф 3, A→F)")
cost,path = dijkstra(graph_3,'A','F')
print("Шлях:", path)
print("Вага:", cost)

print("\nSCC (Граф 2)")
print(kosaraju(graph_2))
