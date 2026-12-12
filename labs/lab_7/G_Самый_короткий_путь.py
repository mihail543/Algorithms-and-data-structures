N = int(input())
dist = []
for _ in range(N):
    dist.append(list(map(int, input().split())))

for k in range(N):
    for i in range(N):
        for j in range(N):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

flag = False
for i in range(N):
    if dist[i][i] < 0:
        flag = True
        break

if flag:
    print(-1)
else:
    ans = float('inf')
    for i in range(N):
        for j in range(N):
            if i != j and dist[i][j] < ans:
                ans = dist[i][j]
    print(ans)
