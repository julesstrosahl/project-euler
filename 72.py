from functools import cache, reduce
from math import ceil, sqrt


@cache
def is_prime(num):
    if num == 1:
        return False
    for div in range(2, int(sqrt(abs(num))) + 1):
        if num % div == 0:
            return False
    return True


def get_prime_factors(num):
    cur_factors = set()
    for div in range(2, ceil(sqrt(num) + 1)):
        if num % div == 0:
            cur_factors.add(div)
            cur_factors.add(int(num / div))
    cur_factors.add(num)
    cur_factors.add(1)
    return set(filter(lambda x: is_prime(x), cur_factors))


ans = 0
for d in range(2, int(1e6 + 1)):
    # for d in range(2, 9):
    if d % 1e5 == 0:
        print(d)
    totient = int(reduce(lambda x, p: x * (1 - (1 / p)), get_prime_factors(d), d))
    ans += totient

print(ans)
