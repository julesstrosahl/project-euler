ans = 0
n = 1

while True:
    b = 0
    x = 0

    new_ans = 0
    while True:
        b += 1
        x = b ** n
        if x < 10 ** (n-1):
            continue
        if x >= 10 ** (n):
            break

        new_ans += 1
        ans += 1

    if new_ans == 0:
        break
    n += 1

print(ans)