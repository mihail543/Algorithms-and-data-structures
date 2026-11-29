n, m = map(int,input().split())

matrix = [[0] * n for i in range(n)]
for i in range(m):
    x, y = map(int,input().split())
    matrix[x-1][y-1], matrix[y-1][x-1] = 1, 1

f = "YES"
for i in range(n):
    for j in range(n):
        if matrix[i][j] == 0 and i != j:
            f = "NO"
            break

print(f)
