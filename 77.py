from functools import cache
from math import sqrt


@cache
def is_prime(num):
    if num == 1:
        return False
    for div in range(2, int(sqrt(abs(num))) + 1):
        if num % div == 0:
            return False
    return True


@cache
def get_summations(n, k=None):
    if k is None:
        k = n - 1
    if not is_prime(k):
        return get_summations(n, k - 1)
    if n == 0:
        return 1
    if n < 0 or k <= 0:
        return 0
    return get_summations(n - k, k) + get_summations(n, k - 1)


ans = 0
while True:
    if ans % 100 == 0:
        print(ans)
    ans += 1
    if get_summations(ans) < 5000:
        continue
    break

print(ans)
