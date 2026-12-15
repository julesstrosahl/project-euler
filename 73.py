from math import ceil, floor, inf


def gcd(a, b):
    if 0 in [a, b]:
        return a or b
    p = 0
    while (a | b) & 1 == 0:
        a >>= 1
        b >>= 1
        p += 1

    while a & 1 == 0:
        a >>= 1

    while b != 0:
        while b & 1 == 0:
            b >>= 1
        if a > b:
            [a, b] = [b, a]

        b = b - a

    return a << p


best_diff = inf
start = 1 / 3
stop = 1 / 2
ans = 0
for d in range(1, 12001):
    # for d in range(1, 9):
    if d % 1e3 == 0:
        print(d)
    for n in range(ceil(d * start), floor(d * stop) + 1):
        if n / d in [start, stop]:
            continue
        if gcd(n, d) != 1:
            continue
        ans += 1

print(ans)
