n = int(input())

mtr = []
for i in range(n):
    lst = list(map(int,input().split()))
    mtr.append(lst)

f = True
for i in range(n):
    for j in range(n):
        if mtr[i][j] != mtr[j][i] or mtr[i][i] == 1:
            f = False
            break


print("YES" if f else "NO")
