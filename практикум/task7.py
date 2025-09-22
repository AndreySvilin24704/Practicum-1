text=input()
words=text.split()
min_len=len(words[0])
for i in words:
    if len(i)<min_len:
        min_len=len(i)
print(min_len)