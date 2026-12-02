ans = 0
for i in range(1,int(1e6)):
    stri = str(i)
    if stri != stri[::-1]:
        continue
    bini = '{0:b}'.format(i)
    if bini != bini[::-1]:
        continue
    ans += i

print(ans)