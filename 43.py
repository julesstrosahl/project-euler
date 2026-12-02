from itertools import permutations

divs = (2,3,5,7,11,13,17)
ans = 0
for numstr in ("".join(t) for t in permutations((str(x) for x in range(0,10)),10)):
    si = 1
    valid = True
    for div in divs:
        num2 = int("".join(numstr[i] for i in range(si,si+3)))
        si += 1
        if num2 % div == 0:
            continue
        valid = False
        break
    if not valid:
        continue
    ans += int(numstr)
    print(int(numstr))

print(ans)