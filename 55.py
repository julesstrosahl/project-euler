def step(num):
    rev = int(str(num)[::-1])
    out = num + rev
    if out == num:
        return None
    return out

def step_to_palindrome(num):
    valid = False
    cur_visited = set()
    for i in range(50):
        cur_visited.add(num)
        num = step(num)
        if num is None:
            break
        strnum = str(num)
        if strnum == strnum[::-1]:
            valid = True
            break

    return valid

ans = 0
for x in range(1,10000):
    if not step_to_palindrome(x):
        ans += 1

print(ans)