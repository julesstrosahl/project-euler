from math import inf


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
target = 3 / 7
ans = []
for d in range(1, int(1e6 + 1)):
    if d % 1e5 == 0:
        print(d)
    for n in range(int(d * target), 0, -1):
        if d == 7 and n == 3:
            continue
        diff = target - (n / d)
        if diff > best_diff:
            break
        if diff < best_diff and gcd(n, d) == 1:
            best_diff = diff
            ans = [n, d]

print(ans)
