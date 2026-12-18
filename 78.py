from functools import cache
from math import e, factorial, sqrt, pi
from sys import setrecursionlimit
from threading import Thread, stack_size


@cache
def get_summations_slow(n, k=None):
    if k is None:
        k = n
    if n == 0:
        return 1
    if n < 0 or k <= 0:
        return 0
    return get_summations_slow(n - k, k) + get_summations_slow(n, k - 1)


@cache
def polygonal(s, n):
    if n % 2 == 0:
        n = -n / 2
    else:
        n = (n + 1) / 2
    return int(n * ((s - 2) * n + (4 - s)) / 2)


@cache
def get_summations(n):
    if n < 10:
        return get_summations_slow(n)
    out = 0
    sign = 1
    k = 1
    p = polygonal(5, k)
    while n - p >= 0:
        p = polygonal(5, k)
        out += sign * get_summations(n - p)
        # print(sign, n, p, k, get_summations(n - p))

        k += 1
        if k % 2 != 0:
            sign *= -1

    return out


ans = 1
while True:
    ans += 1
    summations = get_summations(ans)
    if summations % 1000000 != 0:
        continue
    break

print(ans)
