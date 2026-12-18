from functools import cache


@cache
def get_summations(n, k=None):
    print(n, k)
    if k is None:
        k = n - 1
    if n == 0:
        return 1
    if n < 0 or k <= 0:
        return 0
    return get_summations(n - k, k) + get_summations(n, k - 1)


print(get_summations(100))
