from math import floor, inf, sqrt

def check_repeating_fraction_recurse(whole, target, nums,repeat,i=None):
    if i is None:
        i = 0
    elif i == len(nums):
        i = 0
        repeat -= 1

    if i == len(nums)-1 and repeat <= 0:
        num = 1/nums[i]
    else:
        last_num = check_repeating_fraction_recurse(nums,repeat,i+1)
        num = 1/(nums[i]+last_num)
    return num

def check_repeating_fraction(square, nums, repeat):
    target = sqrt(square)
    if target % 1 == 0:
        return [target,inf]
    whole = floor(target)
    num = check_repeating_fraction_recurse(whole, target, nums, repeat)
    diff = abs(target - (whole + num))
    return [num,diff]

max_l = 25
max_l_observed = 0
num_repeat = 20
max_diff = 0
ans = 0
for x in range(2,10001):
    x_done = False
    last_nums_list = [([], inf)]
    print(x)
    for l in range(1,max_l+1):
        nums_list = []
        for [nums, last_diff] in last_nums_list:
            for num in range(1,10):
                new_nums = (*nums,num)
                print(new_nums)
                if len(set(new_nums)) == 1 and len(new_nums) > 1:
                    nums_list.append((new_nums, last_diff))
                    continue
                [_, diff] = check_repeating_fraction(x, new_nums, 1)
                if diff >= last_diff:
                    continue
                nums_list.append((new_nums, diff))
                [_, diff] = check_repeating_fraction(x,new_nums,num_repeat)
                if diff <= max_diff:
                    print(x,new_nums,diff)
                    if l % 2 == 1:
                        ans += 1
                    if l > max_l_observed:
                        if l == max_l:
                            print("Reached max l")
                        max_l_observed = l
                    x_done = True
                    break
            if x_done:
                break
        if x_done:
            break

        last_nums_list = nums_list

        
print(ans, max_l_observed)