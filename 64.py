from itertools import combinations
from math import ceil, floor, sqrt


def check_repeating_fraction_recurse(whole, target, nums, repeat, i=0):
    if i == len(nums):
        i = len(nums)-1
        repeat -= 1

    if i == len(nums)-1 and repeat <= 0:
        [num, den, last_diff] = [1, nums[i], None]
    else:
        res = check_repeating_fraction_recurse(whole, target, nums, repeat, i+1)
        if res is None:
            return None
        [num, den, last_diff] = res
        new_num = den
        den = nums[i]
        [num, den] = [new_num, den]

    print(num,den)
    diff = abs(target - (whole+num/den))
    if last_diff is not None and last_diff < diff:
        print(last_diff,diff)
        return None
    return [num, den, diff]

def check_repeating_fraction(square, nums, num_digits):
    target = sqrt(square)
    whole = floor(target)
    repeat = ceil(num_digits / len(nums))
    res = check_repeating_fraction_recurse(whole, target, nums, repeat)
    if res is None:
        return None
    [num, den, diff] = res
    return [num,den,diff]

check_repeating_fraction(23,(1,3,1,8),20)

# max_l = 0
# num_digits = 20
# ans = 0
# for x in range(2,14):
#     for l in range(1,20):
#         for nums in combinations(range(1,10),l):
#             if x == 3 and nums == (1,2):
#                 print("bah")
#             res = check_repeating_fraction(x,nums,num_digits)
#             if res is None:
#                 continue
#             if l > max_l:
#                 max_l = l
#             print(x, nums)
#             ans += 1

# print(max_l,ans)