def floyd_warshall(dist, N):
    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dist[i][k] != -1 and dist[k][j] != -1:
                    if dist[i][j] == -1 or dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
    return dist

N, S, F = map(int, input().split())
S -= 1
F -= 1

graph = []
for i in range(N):
    graph.append(list(map(int, input().split())))

result = floyd_warshall(graph, N)[S][F]

print(result)
