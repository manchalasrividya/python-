def s(x):
    c=len(x)-1
    while c>=0:
        yield x[c]
        c=c-1
s1=s("vidya")
for i in s1:
    print(i)
