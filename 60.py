from collections import defaultdict
from itertools import combinations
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

def check_combo(a,b):
    return is_prime(int(str(a)+str(b))) and is_prime(int(str(b)+str(a)))

def check_combos(combo):
    sub_combos = combinations(combo, 2)
    valid = True
    for sub_combo in sub_combos:
        if check_combo(*sub_combo):
            continue
        valid = False
        break
    if not valid:
        return None
    return combo

primes = [3]
prime_map = defaultdict(list)
x = 3
target_num_primes = 5
num_primes = 2
done = False
cur_combo = (3,)
while not done:
    x += 2
    if not is_prime(x):
        continue
    combo = check_combos((x,*cur_combo))
    if combo is None:
        continue
    cur_combo = combo
    if num_primes == target_num_primes:
        done = True
        break
    else:
        num_primes += 1
    
    primes.append(x)

print(cur_combo)