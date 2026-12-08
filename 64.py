from math import ceil, floor, inf, sqrt
from sys import setrecursionlimit


def check_repeating_fraction_recurse(whole, target, nums, repeat, i=None):
    check_diff = False
    if i is None:
        i = 0
    elif i == len(nums):
        i = 0
        repeat -= 1

    if i == len(nums) - 1 and repeat <= 0:
        num = 1 / nums[i]
        last_diff = None
        valid = True
    else:
        last_num = check_repeating_fraction_recurse(whole, target, nums, repeat, i + 1)
        # if not valid:
        #     return [last_num, last_diff, valid]
        num = 1 / (nums[i] + last_num)

    valid = True
    return num


def check_repeating_fraction(square, nums, num_digits):
    target = sqrt(square)
    if target % 1 == 0:
        return [target, inf, False]
    whole = floor(target)
    repeat = max(ceil(num_digits / len(nums)) - 1, 0)
    num = check_repeating_fraction_recurse(whole, target, nums, repeat)
    diff = abs(target - (whole + num))
    return [num, diff, True]


max_l = 30
max_l_observed = 0
min_diff_rejected = inf
num_digits = 30
max_diff = 9e-16
ans = 0

for x in range(2,10001):
    x_done = False
    last_nums_list = [(inf, [])]
    if x % 10 == 0:
        print(x, max_l_observed, min_diff_rejected)
    for l in range(1, max_l + 1):
        nums_list = []
        any_better = False
        for [last_diff, nums] in last_nums_list:
            for num in range(1, 10):
                new_nums = (num, *nums)
                if len(set(new_nums)) == 1 and len(new_nums) > 1:
                    nums_list.append((last_diff, new_nums))
                    continue
                [_, diff, valid] = check_repeating_fraction(x, new_nums, 0)
                if not valid:
                    continue
                if diff >= last_diff:
                    continue
                nums_list.append((last_diff, new_nums))
                [_, diff, valid] = check_repeating_fraction(x, new_nums, num_digits)
                if diff <= max_diff:
                    print(x, new_nums, diff)
                    if l % 2 == 1:
                        ans += 1
                    if l > max_l_observed:
                        if l == max_l:
                            print("Reached max l")
                        max_l_observed = l
                    x_done = True
                    break
                elif diff < min_diff_rejected:
                    min_diff_rejected = diff
            if x_done:
                break
        if x_done:
            break
        last_nums_list = nums_list


print(ans, max_l_observed)
