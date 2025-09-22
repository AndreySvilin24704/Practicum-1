fst=input()
scnd=input()
thrd=input()
result=""
for sym in a + b + c:
    if ((sym in fst and sym not in scnd and sym not in thrd) or
        (sym in scnd and sym not in fst and sym not in thrd) or
        (sym in thrd and sym not in fst and sym not in scnd)):
        if sym not in result:
            result+=sym
print(result)