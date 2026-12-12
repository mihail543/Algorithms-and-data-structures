N, M = map(int, input().split())
INF = float('inf')

dist = [[INF] * N for _ in range(N)]
for i in range(N):
    dist[i][i] = 0

for _ in range(M):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    dist[u][v] = w
    dist[v][u] = w

for k in range(N):
    for i in range(N):
        for j in range(N):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

best_vertex = 1
min_max_dist = INF

for i in range(N):
    current_max = 0
    for j in range(N):
        if dist[i][j] > current_max:
            current_max = dist[i][j]
            
    if current_max < min_max_dist:
        min_max_dist = current_max
        best_vertex = i + 1

print(best_vertex)
