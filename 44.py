def p(n):
    return (n*(3*n-1))/2

ps = []
pset = set()

ans = 0
n = 1
while True:
    num = p(n)
    ps.append(num)
    pset.add(num)
    visited = set()
    for n2 in range(1,n):
        num2 = ps[n2-1]
        if num2 in visited:
            continue
        num3 = num - num2
        visited.add(num3)
        num4 = num3-num2
        if num3 in pset and num4 in pset:
            ans = num4
            break
    if ans != 0:
        break
    n += 1

print(int(ans))