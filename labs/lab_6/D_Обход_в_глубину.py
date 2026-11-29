def dfs(start):
    visited[start] = 1
    for i in range(n):
        if  matrix[start][i] == 1 and not visited[i]:
            dfs(i)


n, m = map(int,input().split())
visited = [0]*n
matrix = []
for i in range(n):
    lst = list(map(int,input().split()))
    matrix.append(lst)

dfs(m-1)

print(visited.count(1))
