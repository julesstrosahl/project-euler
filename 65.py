from fractions import Fraction
from itertools import chain
from math import ceil


def check_continued_fraction(nums, repeat=0, i=0, num_digits=None):
    nums = [Fraction(x) for x in nums]
    if num_digits is not None:
        repeat = ceil(num_digits / len(nums))
    if i == len(nums):
        i = 1
        repeat -= 1
    if i == len(nums) - 1 and (repeat <= 0 or len(nums) == 1):
        return Fraction(nums[i])

    return Fraction(nums[i]) + (
        Fraction(1) / check_continued_fraction(nums, repeat, i + 1)
    )


num_len = 100
nums = [2] + list(
    chain.from_iterable([1, 2 * k, 1] for k in range(1, ceil((num_len - 1) / 3) + 1))
)[:num_len]

print(sum(int(c) for c in str(check_continued_fraction(nums).numerator)))
