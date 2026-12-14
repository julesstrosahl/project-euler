with open("p067_triangle.txt") as f:
    triangle_str = f.read()

triangle = [[int(x) for x in row.split()] for row in triangle_str.split("\n")][:-1]


def get(pos):
    x, y = pos
    return triangle[y][x]


def is_valid(pos):
    x, y = pos
    return y >= 0 and y < len(triangle) and x >= 0 and x <= y


def get_best_sum(pos=(0, 0)):
    x, y = pos
    best_sum = 0
    for dx in range(2):
        next_pos = (x + dx, y + 1)
        if not is_valid(next_pos):
            continue
        cur_sum = get_best_sum(next_pos)
        if cur_sum > best_sum:
            best_sum = cur_sum
    return best_sum + get(pos)


q = [((0, 0), get((0, 0)))]
for y in range(1, len(triangle)):
    nq = []
    max_sum = 0
    for (x, y), prev_sum in q:
        for dx in range(2):
            next_pos = (x + dx, y + 1)
            if not is_valid(next_pos):
                continue
            cur_sum = prev_sum + get(next_pos)
            if cur_sum > max_sum:
                max_sum = cur_sum
            nq.append((next_pos, cur_sum))
    # This is only slightly better than brute force, there is a smarter way
    # But it works ¯\_(✿◠‿◠)_/¯ fast enough
    q = list(filter(lambda x: x[1] >= max_sum - 98 * 1.2, nq))


print(max(q, key=lambda x: x[1])[1])
