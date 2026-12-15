from collections import Counter
from functools import cache, reduce
from math import ceil, inf, sqrt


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


best_quotient = inf
ans = 0
for n in range(2, int(1e7 + 1)):
    if n % 100000 == 0:
        print(n)
    totient = int(reduce(lambda x, p: x * (1 - (1 / p)), get_prime_factors(n), n))
    quotient = n / totient
    if quotient >= best_quotient:
        continue
    if Counter(str(n)) != Counter(str(totient)):
        continue
    best_quotient = quotient
    ans = n

print(ans)
