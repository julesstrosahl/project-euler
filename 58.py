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

s = 3
num_prime_diags = 0
num_diags = 1
diag = 1
while True:
    for i in range(4):
        diag += s-1
        num_diags += 1
        if is_prime(diag):
            num_prime_diags += 1
    avg = (num_prime_diags / num_diags)
    if avg < .1:
        break
    s += 2

print(s)