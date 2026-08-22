def sq(x):
    for i in x:
        yield i**2
s=sq([1,2,3,4,5])
for i in s:
    print(i)
