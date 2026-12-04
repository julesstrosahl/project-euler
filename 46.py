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

x = 1
while True:
    x += 2
    if is_prime(x):
        continue
    s = 1
    valid = False
    while 2*s**2 < x:
        if not is_prime(x - 2*s**2):
            s += 1
            continue

        valid = True
        break

    if not valid:
        print(x)
        break
