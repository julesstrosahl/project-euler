from functools import cache
from itertools import combinations
from random import randint
import re


def is_prime(x, k=5):
    if x <= 1:
        return False
    if x <= 3:
        return True
    if x % 2 == 0:
        return False
    for i in range(k):
        a = randint(2, x - 2)
        if pow(a, x - 1, x) != 1:
            return False
    return True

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
cur_strs = None
cur_set = None
cur_max = None


def update_cur():
    global cur_strs, cur_set, cur_max
    cur_strs = [str(x) for x in cur_combo]
    cur_set = set(cur_combo)
    cur_max = max(cur_combo)

update_cur()

@cache
def end_re(x):
    return re.compile(fr"^{x}|{x}$")


while not done:
    x += 2
    strx = str(x)
    if x % 1e6 == 1:
        print(x)
    if not is_prime(x):
        continue
    for y in cur_strs:
        newstrx = end_re(y).sub("",strx)
        if newstrx == strx or newstrx == "":
            continue
        newx = int(newstrx)
        if newx in cur_set or not is_prime(newx) or newx <= cur_max:
            continue
        
        valid = check_combos(newx,cur_combo)
        if not valid:
            continue
        cur_combo = (*cur_combo,newx)
        update_cur()
        print(cur_combo)
        if num_primes == target_num_primes:
            done = True
            break
        else:
            num_primes += 1
        


print(sum(cur_combo), cur_combo, list(combinations(cur_combo,2)))