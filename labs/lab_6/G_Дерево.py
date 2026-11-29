def dfs(start, parent):
    global f
    visited[start] = 1
    
    for i in matrix[start]:
        if visited[i] == 0:
            dfs(i, start)
        elif i != parent:
            f = False

n, m = map(int, input().split())

matrix = [[] for i in range(n)]

for i in range(m):
    lst = list(map(int, input().split()))
    matrix[lst[0] - 1].append(lst[1] - 1)
    matrix[lst[1] - 1].append(lst[0] - 1)

visited = [0] * n
f = True

dfs(0, -1)

if f and visited.count(1) == n:
    print("YES")
else:
    print("NO")
