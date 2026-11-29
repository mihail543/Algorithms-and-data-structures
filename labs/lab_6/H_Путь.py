from collections import deque

n = int(input())

mtr = []
for i in range(n):
    lst = list(map(int, input().split()))
    mtr.append(lst)

start, end = map(int, input().split())
start -= 1
end -= 1

if start == end:
    print(0)
else:
    visited = [False] * n
    parent = [-1] * n 
    q = deque([start])
    visited[start] = True
    
    found = False
    
    while q:
        v = q.popleft()
    
        if v == end:
            found = True
            break
            
        for i in range(n):
            if mtr[v][i] == 1 and not visited[i]:
                visited[i] = True
                parent[i] = v
                q.append(i)
                
    if not found:
        print(-1)
    else:
        path = []
        curr = end
        while curr != -1:
            path.append(curr + 1)
            curr = parent[curr]
            
        path.reverse()
        
        print(len(path) - 1)
        print(*path)
