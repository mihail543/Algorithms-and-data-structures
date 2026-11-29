import sys

sys.setrecursionlimit(100000)

def dfs(start, comp):
    visited[start] = 1
    comp.append(start + 1)
    for neighbor in matrix[start]:
        if not visited[neighbor]:
            dfs(neighbor, comp)

n, m = map(int, input().split())
visited = [0] * n

matrix = [[] for i in range(n)]

for i in range(m):
    lst = list(map(int, input().split()))
    matrix[lst[0] - 1].append(lst[1] - 1)
    matrix[lst[1] - 1].append(lst[0] - 1)

cnt_x = []
vis_x = []
c = 0
v_1 = 0

for i in range(n):
    if visited[i] == 0:
        comp = [] 
        dfs(i, comp)
        
        c += 1
        cnt_x.append(len(comp))
        
        s = ''
        for j in range(len(comp)):
            s = s + str(comp[j]) + ' '
        vis_x.append(s)
        
        v_1 += len(comp)

print(c)
for i in range(len(cnt_x)):
    print(cnt_x[i])
    print(vis_x[i])
