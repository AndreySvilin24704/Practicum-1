text=input()
letters=[]
for sym in text:
    if sym.isalpha() and sym not in letters:
        letters.append(sym)
print(len(letters))