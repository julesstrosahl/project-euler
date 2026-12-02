with open('p042_words.txt') as f:
    words = f.read()[1:-1].split('","')

word_nums = [sum(ord(c)-64 for c in s) for s in words]

max_num = max(word_nums)

n = 1
triangle_nums = set()
x = 0
while x < max_num:
    x = (1/2)*n*(n+1)
    n += 1
    triangle_nums.add(x)

print(sum(1 for y in word_nums if y in triangle_nums))