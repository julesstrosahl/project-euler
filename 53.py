from math import factorial

ans = 0
for n in range(1,101):
    for r in range(1,n+1):
        combs = factorial(n)/(factorial(r)*factorial(n-r))
        if combs <= 1e6:
            continue
        ans += 1

print(ans)