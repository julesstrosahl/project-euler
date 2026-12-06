from collections import defaultdict


nums = defaultdict(list)
def polygonal(s, n):
    return int(n*((s-2)*n+(4-s))/2)

for s1 in range(3,9):
    n = 1
    while True:
        x = polygonal(s1, n)
        n += 1
        if x < 1000:
            continue
        if x > 10000:
            break
        nums[s1].append(x)

pairs = defaultdict(list)
overlap = 2
for s1 in range(3,9):
    for num1 in nums[s1]:
        str_num1 = str(num1)
        for s2 in range(3,9):
            if s1 == s2:
                continue
            for i2, num2 in enumerate(nums[s2]):
                if str_num1[overlap:] != str(num2)[:-overlap]:
                    continue
                pairs[num1].append((s2, i2))


target_size = 6

def get_combo(s1=3, i1=0, combo = None, combo_set=None, combo_s=None, search=False):
    if combo is None or combo_set is None or combo_s is None:
        if combo != combo_set or combo_set != combo_s:
            raise ValueError("Partial Nones")
        combo = []
        combo_set = set()
        combo_s = set()
    else:
        combo = combo.copy()
        combo_set = combo_set.copy()
        combo_s = combo_s.copy()

    num1 = nums[s1][i1]
    if num1 in combo_set or s1 in combo_s:
        return None
    combo.append(num1)
    combo_set.add(num1)
    combo_s.add(s1)

    next_nums = pairs[num1]
    if len(combo) == target_size:
        if not any(nums[s2][i2] == combo[0] for s2, i2 in next_nums):
            return None
        return combo
    
    for s2, i2 in next_nums:
        res = get_combo(s2,i2,combo,combo_set,combo_s)
        if res is None:
            continue
        return res

    if search:
        if i1 < len(nums[s1])-1:
            i1 += 1
        elif s1 < 8:
            s1 += 1
            i1 = 0
        else:
            return None
        combo_set.remove(combo.pop())
        combo_s.remove(s1)
        return get_combo(s1,i1,combo,combo_set,combo_s,search=True)

    return None

    

ans = get_combo(search=True)
print(sum(ans),ans)