from itertools import chain, combinations
from math import inf, sqrt


prime_set = set()
def is_prime(num):
    if num == 1:
        return False
    if num in prime_set:
        return True
    for div in range(2,int(sqrt(abs(num)))+1):
        if num % div == 0:
            return False
    prime_set.add(num)
    return True

target_primes = 8
x = 0
num_digits = 0
replacements = []
done = False
while not done:
    x += 1
    if x >= 10 ** (num_digits):
        num_digits += 1
        replacements = list(chain.from_iterable([[replacements for replacements in combinations(range(num_digits), num_replacements)] for num_replacements in range(1,num_digits)]))
    if len(replacements) < target_primes:
        x = 10 ** num_digits
        continue
    for replacement in replacements:
        num_primes = 0
        primes = []
        for y in range(10):
            stry = str(y)
            strsz = list(str(x))
            if replacement[0] == 0 and y == 0:
                continue

            for i in replacement:
                strsz[i] = stry
            z = int("".join(strsz))
            if not is_prime(z):
                continue
            # print(strsz,stry,replacements)
            num_primes += 1
            primes.append(z)

        if num_primes >= target_primes:
            print(min(primes),primes)
            done = True
            break