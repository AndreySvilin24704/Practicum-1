text=input()
words=text.split()
first=words[0]
for i in words:
    Flag=True
    if i!= first:
        for n in i:
            if i.count(n) > 1:
                Flag = False
        if Flag==True:
            print(i)