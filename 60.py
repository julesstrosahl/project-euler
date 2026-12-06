from collections import defaultdict
from itertools import combinations
from math import ceil, floor, sqrt


def is_prime(num):
    for div in range(2,int(sqrt(abs(num)))+1):
        if num % div == 0:
            return False
    return True

def check_combo(a,b):
    astr = str(a)
    bstr = str(b)
    return is_prime(int(astr+bstr)) and is_prime(int(bstr+astr))

def check_combos(nums):
    for combo in combinations(nums,target_num_primes):
        valid = True
        for sub_combo in combinations(combo, 2):
            if check_combo(*sub_combo):
                continue
            valid = False
            break
        if not valid:
            continue
        return combo
    return None

x = 1
target_num_primes = 5
done = False
primes = [2]

while not done:
    x += 2
    if x % 100000 == 1:
        print(x)
    if not is_prime(x):
        continue
    ys = []
    for y in primes:
        if not check_combo(x,y):
            continue
        ys.append(y)
    primes.append(x)
    combo = check_combos((x,*ys))
    if combo is None:
        continue
    print(sum(combo))
    done = True
    break
    
