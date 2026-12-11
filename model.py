words = open('input.txt', 'r').read().split()

b = {}
for i in range(len(words) - 1):
    bigram = (words[i], words[i+1])
    b[bigram] = b.get(bigram, 0) + 1

print(sorted(b.items(), key= lambda kv: kv[1]))