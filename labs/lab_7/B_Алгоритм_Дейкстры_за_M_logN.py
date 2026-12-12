from heapq import heappush, heappop

num_tests = int(input())
for _ in range(num_tests):
    n, m = map(int, input().split())
    
    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = map(int, input().split())
        graph[u].append(v)
        graph[u].append(w)
        graph[v].append(u)
        graph[v].append(w)
        
    start = int(input())
    
    INF = 2009000999
    dist = [INF] * n
    dist[start] = 0
    pq = [(0, start)]
    
    while pq:
        cur_dist, u = heappop(pq)
        if cur_dist > dist[u]:
            continue
            
        adj = graph[u]
        for i in range(0, len(adj), 2):
            v = adj[i]
            nd = cur_dist + adj[i+1]
            if nd < dist[v]:
                dist[v] = nd
                heappush(pq, (nd, v))
                
    print(' '.join(map(str, dist)))
