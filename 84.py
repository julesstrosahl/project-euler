from collections import Counter
from random import randint
from statistics import mean

square = 0
visits = [0 for i in range(40)]
ccs = set([2, 17, 33])
chs = set([7, 22, 36])
rs = [5, 15, 25, 35]
us = [12, 28]
jail = 10
go = 0
dice_size = 4
for i in range(1000000):
    for j in range(3):
        dice1 = randint(1, dice_size)
        dice2 = randint(1, dice_size)
        if dice1 == dice2 and j == 2:
            dice1 = 0
            dice2 = 0
            square = jail

        square = (square + dice1 + dice2) % 40

        if square in chs:
            ch = randint(1, 16)

            def go_to_next(ixs):
                global square
                for i in [*ixs, ixs[-1]]:
                    if i < square:
                        continue
                    square = i
                    break

            match ch:
                case 1:
                    square = go
                case 2:
                    square = jail
                case 3:
                    square = 11
                case 4:
                    square = 24
                case 5:
                    square = 39
                case 6:
                    square = rs[0]
                case 7:
                    go_to_next(rs)
                case 8:
                    go_to_next(rs)
                case 9:
                    go_to_next(us)
                case 10:
                    square -= 3

        if square in ccs:
            cc = randint(1, 16)
            if cc == 1:
                square = go
            elif cc == 2:
                square = jail

        if square == 30:
            square = jail

        visits[square] += 1
        if dice1 != dice2:
            break

print(
    "".join(
        f"{x:02}"
        for x in sorted((i for i in range(40)), key=lambda i: visits[i], reverse=True)[
            :3
        ]
    )
)
