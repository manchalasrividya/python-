def string(x):
    for i in x:
        yield i
s=string("vidya")
for i in s:
    print(i,end=" ")
