ans = 0
for a in range(100):
    for b in range(100):
        digit_sum = sum(int(c) for c in str(a ** b))
        if digit_sum > ans:
            ans = digit_sum

print(ans)