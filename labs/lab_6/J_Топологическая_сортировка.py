n, m = map(int, input().split())
graph = {i + 1: set() for i in range(n)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].add(v)

arr = list(map(int, input().split()))

color = [0] * (n + 1)

f = True
for u in arr:
    for v in graph[u]:
        if color[v] == 1:
            f = False
            break
    color[u] = 1

if f:
    print("YES")
else:
    print("NO")
