from operator import xor


with open("p059_cipher.txt") as f:
    cipher = [int(x) for x in f.read().split(",")]

with open("p098_words.txt") as f:
    words = set(f.read()[1:-1].split('","'))

keys = ord("a")
keye = ord("z")+1
max_words = 0
ans = 0
for a in range(keys,keye):
    for b in range(keys,keye):
        for c in range(keys,keye):
            key = [a,b,c]
            ascii = []
            for i, x in enumerate(cipher):
                ascii.append(xor(x,key[i%len(key)]))
            out = "".join(chr(code) for code in ascii)
            num_words = sum(1 for word in out.split(" ") if word.upper() in words)
            if num_words > max_words:
                max_words = num_words
                ans = sum(ascii)

print(ans)