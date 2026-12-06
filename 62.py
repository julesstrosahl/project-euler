from collections import Counter, defaultdict


cubes_by_digits = defaultdict(list)

num_digits = 1

target_cubes = 5

b = 1
done = False
while not done:
    x = b ** 3
    if x > 10 ** (num_digits-1):
        for digits, cubes in cubes_by_digits.items():
            # cur_num_digits = sum(digits.values())
            # if cur_num_digits != num_digits:
            #     continue
            if len(cubes) == target_cubes:
                print(min(cubes), cubes)
                done = True
                break
        while x > 10 ** (num_digits-1):
            num_digits += 1
    digits = frozendict(Counter(str(x)))
    cubes_by_digits[digits].append(x)
    b += 1