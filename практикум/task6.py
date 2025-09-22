text=input()
words=text.split()
reversed_words=[]
for w in reversed(words):
    reversed_words.append(w)
print(" ".join(reversed_words))