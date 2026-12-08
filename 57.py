from sys import setrecursionlimit


setrecursionlimit(1010)

def sqrt_fraction(i):
    if i == 0:
        return [1, 2]
    [num, den] = sqrt_fraction(i-1)
    new_num = den
    den = num + den*2
    return [new_num, den]

def osqrt_fraction(i):
    if i == 0:
        return 1/2
    return 1/(2+osqrt_fraction(i-1))

def full_sqrt(i):
    [num, den] = sqrt_fraction(i)
    return [num,den]

print([1+osqrt_fraction(i) for i in range(10)])

ans = 0
for i in range(1000):
    [num, den] = full_sqrt(i)
    if len(str(num)) > len(str(den)):
        ans += 1

print(ans)