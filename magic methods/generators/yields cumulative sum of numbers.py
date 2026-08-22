def s(x):
    c=0
    for i in x:
        c=c+i
        yield c
s1=s([1,2,3])
for c in s1:
    print(c)

