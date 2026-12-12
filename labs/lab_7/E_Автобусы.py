from heapq import heappush, heappop

N = int(input())
d, v = map(int, input().split())
R = int(input())
buses = [[] for i in range(N + 1)]
for i in range(R):
    u, dep, to, arr = map(int, input().split())
    buses[u].append((dep, to, arr))

INF = float("inf")
dist = [INF] * (N + 1)
dist[d] = 0
pq = [(0, d)]
while pq:
    cur_time, u = heappop(pq)
    if cur_time > dist[u]:
        continue
    if u == v:
        break
    for dep, to, arr in buses[u]:
        if dep >= cur_time:
            if arr < dist[to]:
                dist[to] = arr
                heappush(pq, (arr, to))

if dist[v] == INF:
    print(-1)
else:
    print(dist[v])
