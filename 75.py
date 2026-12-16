from collections import Counter
from itertools import chain

leafs = [(3, 4, 5)]
min_leaf_perim = sum(leafs[0])
primitive_perims = {min_leaf_perim: 1}
primitve_perims_mult = Counter((min_leaf_perim,))
matrices = [
    [[1, -2, 2], [2, -1, 2], [2, -2, 3]],
    [[1, 2, 2], [2, 1, 2], [2, 2, 3]],
    [[-1, 2, 2], [-2, 1, 2], [-2, 2, 3]],
]


# Doing it myself for a challenge :)
def matrix_mul(a, b):
    if len(a[0]) != len(b):
        return None
    num_rows = len(a)
    num_cols = len(b[0])
    out = []
    for i in range(num_rows):
        row = []
        out.append(row)
        for j in range(num_cols):
            num = 0
            for k in range(len(b)):
                num += a[i][k] * b[k][j]
            row.append(num)
    return out


def generate_primtives(n):
    global leafs, min_leaf_perim
    while n > min_leaf_perim:
        new_leafs = []
        for leaf in leafs:
            if sum(leaf) >= n:
                new_leafs.append(leaf)
                continue
            for matrix in matrices:
                new_leafs.append(
                    tuple(chain.from_iterable(matrix_mul(matrix, [[x] for x in leaf])))
                )
        leafs = new_leafs
        leaf_perims = [sum(leaf) for leaf in leafs]
        primitive_perims.update((leaf_perim, 1) for leaf_perim in leaf_perims)
        primitve_perims_mult.update(leaf_perims)
        min_leaf_perim = min(leaf_perims)

    for base, mult in primitive_perims.items():
        while base * mult < n:
            mult += 1
            primitive_perims[base] = mult
            primitve_perims_mult[base * mult] += 1


ans = 0
n = int(1.5e6)
generate_primtives(n)
for p in range(3, n + 1):
    if p % 1e4 == 0:
        print(p)
    num_solutions = primitve_perims_mult[p]
    if num_solutions == 1:
        ans += 1

print(ans)
