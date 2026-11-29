from sys import setrecursionlimit

setrecursionlimit(100000)

def dfs(start):
    global f
    visited[start] = 1
    for i in range(n):
        if mtr[start][i] == 1:
            if visited[i] == 0:
                dfs(i)
            elif visited[i] == 1:
                f = False
    visited[start] = 2


n = int(input())

mtr = []
for i in range(n):
    lst = list(map(int, input().split()))
    mtr.append(lst)

visited = [0] * n
f = True

for i in range(n):
    if visited[i] == 0:
        dfs(i)
    if not f:
        break

if f: print(0)
else: print(1)
