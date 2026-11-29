from collections import deque
import sys

input_data = sys.stdin.read().split()
if not input_data:
    exit()

n = int(input_data[0])
x1, y1 = int(input_data[1]) - 1, int(input_data[2]) - 1
x2, y2 = int(input_data[3]) - 1, int(input_data[4]) - 1

dx = [-2, -1, 1, 2, 2, 1, -1, -2]
dy = [1, 2, 2, 1, -1, -2, -2, -1]

parent = [[None] * n for _ in range(n)]
visited = [[False] * n for _ in range(n)]

q = deque([(x1, y1)])
visited[x1][y1] = True

while q:
    x, y = q.popleft()
    
    if x == x2 and y == y2:
        break
        
    for i in range(8):
        nx = x + dx[i]
        ny = y + dy[i]
        
        if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny]:
            visited[nx][ny] = True
            parent[nx][ny] = (x, y)
            q.append((nx, ny))

path = []
curr = (x2, y2)

while curr is not None:
    path.append(curr)
    curr = parent[curr[0]][curr[1]]

path.reverse()

print(len(path) - 1)
for x, y in path:
    print(x + 1, y + 1)
