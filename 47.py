from math import ceil, sqrt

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

def get_num_prime_factors(num):
    factors = set()
    for div in range(2,ceil(sqrt(num))):
        if num % div == 0:
            if is_prime(div):
                factors.add(div)
            if is_prime(num/div):
                factors.add(num/div)
    return len(factors)

x = 1
num_factors = 4
nums_count = 0
while True:
    x += 1
    if get_num_prime_factors(x) >= num_factors:
        nums_count += 1
    else:
        nums_count = 0
    if nums_count == num_factors:
        break

print(x-num_factors+1)