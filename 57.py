from sys import setrecursionlimit


setrecursionlimit(1010)

def sqrt_fraction(i):
    if i == 0:
        return [1, 2]
    [num, den] = sqrt_fraction(i-1)
    num += 2*den
    return [den, num]

def full_sqrt(i):
    [num, den] = sqrt_fraction(i)
    return [num+den,den]

ans = 0
for i in range(1000):
    [num, den] = full_sqrt(i)
    if len(str(num)) > len(str(den)):
        ans += 1

print(ans)