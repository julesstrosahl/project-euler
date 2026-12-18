from decimal import Decimal, getcontext
from math import sqrt

getcontext().prec = 102

print(
    sum(
        [
            sum(int(c) for c in "".join(str(Decimal(x).sqrt())[:101].split(".")))
            for x in range(2, 101)
            if sqrt(x) % 1 != 0
        ]
    )
)
