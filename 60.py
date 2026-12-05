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

def check_combos(x):
    combos = combinations([x,*prime_map[x]], num_primes)
    for combo in combos:
        sub_combos = combinations(combo, 2)
        valid = True
        for sub_combo in sub_combos:
            if check_combo(*sub_combo):
                continue
            valid = False
            break
        if not valid:
            continue
        return combo

    return None

primes = [2]
prime_map = defaultdict(list)
x = 1
target_num_primes = 5 
num_primes = 2
done = False
cur_combo = (3)
while not done:
    x += 2
    if not is_prime(x):
        continue
    for y in primes:
        if not check_combo(y,x):
            continue
        prime_map[x].append(y)
        prime_map[y].append(x)
        if len(prime_map[x]) >= 3 or len(prime_map) >= 3:
            combo = check_combos(x) or check_combos(y)
            if combo is None:
                continue
            cur_combo = combo
            if num_primes == target_num_primes:
                done = True
            else:
                num_primes += 1
            break
    
    primes.append(x)
