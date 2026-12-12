def dijkctra(graph, start, end):
    n = len(graph)
    visited = [False]*n
    dist = [float("inf")]*n
    dist[start] = 0 
    for i in range(n):
        min_dist = float("inf")
        min_index = -1 
        for j in range(n):
            if not visited[j] and dist[j] < min_dist:
                min_dist = dist[j]
                min_index = j
        if min_index == -1:
            break
        visited[min_index] = True
        for j in range(n):
            if graph[min_index][j]>=0:
                new_dist = dist[min_index] + graph[min_index][j]
                if new_dist < dist[j]:
                    dist[j] = new_dist
    return dist[end] if dist[end] != float("inf") else -1

N, S, F = map(int,input().split())
S -= 1
F -= 1
graph = []
for i in range(N):
    graph.append(list(map(int, input().split())))
print(dijkctra(graph, S, F))
