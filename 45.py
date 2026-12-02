from math import inf


def t(n):
    return (n*(n+1))/2

def p(n):
    return (n*(3*n-1))/2

def h(n):
    return n*(2*n-1)

fs = (t,p,h)
ns = [0 for f in fs]
maxs = [0 for f in fs]
sets = [set() for f in fs]

def step(i,maxcheck=None):
    if maxcheck is not None and maxcheck <= maxs[i]:
        return maxs[i]
    ns[i] += 1
    num = fs[i](ns[i])
    maxs[i] = num
    sets[i].add(num)
    if maxcheck is not None and maxcheck > num:
        return step(i,maxcheck)
    return num

while True:
    num = step(0)
    valid = True
    for i in range(1,len(fs)):
        step(i,num)
        if num not in sets[i]:
            valid = False
    if not valid:
        continue
    if num == 40755 or num == 1:
        print(num)
        continue
    print(int(num))
    break