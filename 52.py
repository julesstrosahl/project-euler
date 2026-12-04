x = 0

while True:
    x += 1
    digits = set(str(x))
    valid = True
    for mult in range(2,7):
        if set(str(x*mult)) == digits:
            continue
        valid = False
        break
    if not valid:
        continue
    print(x)
    break