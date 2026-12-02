ans = 0
for n in range(2,10):
    for x in range(1,int(1e9)):
        s = "".join(str(i*x) for i in range(1,n+1))
        if len(s) > 9:
            break
        if len(s) < 9:
            continue
        if not all(str(k) in s for k in range(1,10)):
            continue
        y = int(s)
        if y > ans:
            ans = y

print(ans)