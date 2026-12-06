from collections import defaultdict
from itertools import combinations
from math import ceil, floor, sqrt


prime_n = 2
prime_end = 2
prime_set = set()
def erato(new_n):
    global prime_n, prime_end
    new_end = ceil(sqrt(new_n))+1
    cur_comp_set = set()
    for p in range(2, new_end):
        if new_n < 200:
            print(p)
        if p in cur_comp_set:
            continue
        for i in range(max(p ** 2, prime_n), new_n+1, p):
            cur_comp_set.add(i)

    prime_set.update({n for n in range(prime_n, new_n+1) if n not in cur_comp_set})
    if new_n < 200:
        print(new_n, prime_set)
    prime_end = new_end
    prime_n = new_n

def is_prime(x):
    global prime_n
    if x > prime_n:
        erato(x)
    return x in prime_set

def check_combo(a,b):
    astr = str(a)
    bstr = str(b)
    return is_prime(int(astr+bstr)) and is_prime(int(bstr+astr))

def check_combos(x, cur_combo):
    valid = True
    for y in cur_combo:
        if check_combo(x,y):
            continue
        valid = False
        break
    return valid

x = 3
target_num_primes = 5
num_primes = 2
done = False
cur_combo = (3,)
erato(100)
while not done:
    x += 2
    if x % 100000 == 1:
        print(x)
    if not is_prime(x):
        continue
    valid = check_combos(x,cur_combo)
    if not valid:
        continue
    cur_combo = (x,*cur_combo)
    print(cur_combo)
    if num_primes == target_num_primes:
        done = True
        break
    else:
        num_primes += 1

print(cur_combo)