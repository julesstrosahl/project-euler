from collections import OrderedDict, defaultdict
from math import sqrt


def is_prime(num):
    if num == 1:
        return False
    for div in range(2,int(sqrt(abs(num)))+1):
        if num % div == 0:
            return False
    return True

num_digits = 4
primes_groups = defaultdict(OrderedDict)
for x in range(10**(num_digits-1)+1,10**num_digits,2):
    if not is_prime(x):
        continue
    primes_groups[frozenset(str(x))][x] = True

num_terms = 3
done = False
for primes_group in primes_groups.values():
    if len(primes_group) < num_terms:
        continue
    primes = tuple(primes_group.keys())
    for i in range(len(primes)-num_terms+1):
        for j in range(i+1,len(primes)-num_terms+2):
            primek = primes[j]+(primes[j]-primes[i])
            if primek not in primes_group:
                continue
            if primes[i] == 1487:
                print("valid")
                continue
            print("".join(str(x) for x in (primes[i],primes[j],primek)))
            done = True
            break
        if done:
            break
    if done:
        break