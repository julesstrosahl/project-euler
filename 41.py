from itertools import permutations
from math import sqrt


primes = set()
def is_prime(num):
    if num == 1:
        return False
    if num in primes:
        return True
    for div in range(2,int(sqrt(abs(num)))+1):
        if num % div == 0:
            return False
    primes.add(num)
    return True

ans = 0
l = 1
for l in range(1,10):
    nums = reversed(list(int("".join(t)) for t in (permutations((str(x) for x in range(1,l+1)),l))))
    for num in nums:
        if not is_prime(num):
            continue
        ans = num
        break

    l += 1

print(ans)