from collections import defaultdict
from heapq import heappop, heappush
from math import inf

with open("p083_matrix.txt") as f:
    matrix = [[int(s) for s in line.split(",")] for line in f.read().split("\n")[:-1]]


def get(pos):
    x, y = pos
    return matrix[y][x]


def is_valid(pos):
    x, y = pos
    return y >= 0 and y < len(matrix) and x >= 0 and x < len(matrix[0])


ans = None
q = [(get((0, 0)), (0, 0))]
dist = defaultdict(lambda: inf)
dist[(0, 0)] = get((0, 0))
while len(q) > 0:
    prev_sum, prev_pos = heappop(q)
    x, y = prev_pos
    for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        nx = x + dx
        ny = y + dy
        next_pos = (nx, ny)
        if x == len(matrix[0]) - 1 and y == len(matrix) - 1:
            ans = dist[(x, y)]
            break
        if not is_valid(next_pos):
            continue
        cur_sum = dist[prev_pos] + get(next_pos)
        if dist[next_pos] <= cur_sum:
            continue
        dist[next_pos] = cur_sum
        heappush(q, (cur_sum, next_pos))

    if ans is not None:
        break

print(ans)
