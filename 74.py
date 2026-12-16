from functools import cache


@cache
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def factorial_digits(n):
    return sum(factorial(int(c)) for c in str(n))


ans = 0

for n in range(1, int(1e6) + 1):
    # for n in range(69, 70):
    visited = set()
    x = n
    i = 0
    while x not in visited:
        i += 1
        visited.add(x)
        x = factorial_digits(x)

    if i == 60:
        ans += 1

print(ans)
