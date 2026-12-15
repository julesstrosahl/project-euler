from itertools import chain

num_inner = 5
max_num = 10
num_digits = 16

outer_mods = set((1, 2))


def get_run(ring, inner_i):
    ixs = [inner_i + num_inner, inner_i]
    if inner_i == num_inner - 1:
        ixs.append(0)
    else:
        ixs.append(inner_i + 1)
    return [ring[i] for i in ixs]


def get_sum(ring, inner_i):
    return sum(get_run(ring, inner_i))


def generate_rings(allowed_sum=9, rings=None):
    if rings is None:
        rings = [([], set())]
    new_rings = []
    done = False
    for ring, contained in rings:
        if len(ring) > num_inner + 1 and ring[num_inner] > ring[-1]:
            continue
        inner_i = len(ring) - num_inner - 1
        if inner_i >= 0 and get_sum(ring, inner_i) != allowed_sum:
            continue
        if len(ring) == num_inner * 2:
            new_rings.append((ring, contained))
            done = True
            continue
        for num in range(1, max_num + 1):
            if num in contained:
                continue
            new_ring = [*ring, num]
            new_contained = contained.copy()
            new_contained.add(num)
            new_rings.append((new_ring, new_contained))
    if done or len(new_rings) == 0:
        return new_rings
    return generate_rings(allowed_sum, new_rings)


ans = 0
for allowed_sum in range(6, max_num * 3 - 3 + 1):
    for ring, contained in generate_rings(allowed_sum):
        num = int(
            "".join(
                chain.from_iterable(
                    [str(x) for x in get_run(ring, inner_i)]
                    for inner_i in range(num_inner)
                )
            )
        )
        if len(str(num)) != num_digits:
            continue
        if num > ans:
            ans = num

print(ans)
