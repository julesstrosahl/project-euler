from functools import reduce
from operator import mul


def d(n):
    x = n
    p = 0
    while x > 0:
        num_digits = ((10 ** (p+1)) - (10 ** p))*(p+1)
        if num_digits > x:
            break
        x -= num_digits
        p += 1

    num = (10**p) + ((x-1) // (p+1))
    i = (x-1) % (p+1)
    return int(str(num)[i])

ans = (d(10 ** p) for p in range(7))
print(reduce(mul,ans,1))