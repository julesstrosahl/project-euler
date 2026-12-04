from math import sqrt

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

num_digits = 4
primes = []
for x in range(1,int(1e6),2):
    if not is_prime(x):
        continue
    primes.append(x)

prime_sum = 0
start_l = 0
for i in range(len(primes)):
    prime_sum += primes[i]
    if prime_sum > 1e6:
        start_l = i
        break

done = False
for l in range(start_l,1,-1):
    for i in range(len(primes)-l+1):
        num = sum(primes[i:i+l])
        if num > 1e6 or not is_prime(num):
            continue
        print(num)
        done = True
        break
    if done:
        break
