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

num_ans = 0
ans = 0
x = 9
while num_ans < 11:
    x += 1
    strx = str(x)
    valid = True
    for i in range(len(strx),0,-1):
        if is_prime(int(strx[-i:])):
            continue
        valid = False
        break

    if not valid:
        continue

    for i in range(len(strx),0,-1):
            if is_prime(int(strx[:i])):
                continue
            valid = False
            break

    if not valid:
        continue

    ans += x
    num_ans += 1

print(ans)