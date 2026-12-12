from heapq import heappush, heappop

N = int(input())
prices = list(map(int, input().split()))
M = int(input())

graph = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    graph[u].append(v)
    graph[v].append(u)

if N == 1:
    print(0)
else:
    INF = float('inf')
    dist = [INF] * N
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        current_cost, u = heappop(pq)
        if current_cost > dist[u]:
            continue
        if u == N - 1:
            print(current_cost)
            break
        for v in graph[u]:
            new_cost = current_cost + prices[u]
            if new_cost < dist[v]:
                dist[v] = new_cost
                heappush(pq, (new_cost, v))
    else:
        print(-1)
