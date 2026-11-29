n = int(input())

cnt_ist = 0
ist=[]
cnt_st = 0
st=[]
mtr = []
for i in range(n):
    lst = list(map(int,input().split()))
    if lst.count(0) == n:
        cnt_st += 1
        st.append(i+1)
    mtr.append(lst)

for i in range(n):
    cnt_0 = 0
    for j in range(n):
        if mtr[j][i] == 0:
            cnt_0 += 1
    if cnt_0 == n:
        cnt_ist += 1
        ist.append(i+1)

print(cnt_ist)
for el in ist: print(el)
print(cnt_st)
for el in st: print(el)
