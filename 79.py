from collections import defaultdict

with open("p079_keylog.txt") as f:
    keylogs = [[int(x) for x in keylog] for keylog in f.read().split("\n")[:-1]]

digit_comps = {}

for keylog in keylogs:
    for i in range(len(keylog)):
        for j in range(len(keylog)):
            if i == j:
                continue
            # This could be less repetitive :)
            a = keylog[i]
            b = keylog[j]
            if a not in digit_comps:
                digit_comps[a] = (set(), set())
            if b not in digit_comps:
                digit_comps[b] = (set(), set())
            if i < j:
                digit_comps[a][0].add(b)
                digit_comps[b][1].add(a)
            else:
                digit_comps[b][0].add(a)
                digit_comps[a][1].add(b)

out = []
while True:
    added = None
    for digit, [before, after] in digit_comps.items():
        if len(after) != 0:
            continue
        out.append(digit)
        added = digit
        break
    if added is None:
        break
    del digit_comps[added]
    for digit, [before, after] in digit_comps.items():
        after.discard(added)

print("".join(str(x) for x in out))
