ans = 0
max_solutions = 0
for p in range(4,1001):
    num_solutions = 0
    for a in range(1,p-1):
        if (a**2 + 1) > (p-a-1)**2:
            break
        for b in range(1,p-1-a):
            c = p-a-b
            ab = a ** 2 + b ** 2
            c2 = c ** 2
            if ab > c2:
                break
            elif ab == c2:
                num_solutions += 1
    if num_solutions > max_solutions:
        ans = p
        max_solutions = num_solutions

print(ans)