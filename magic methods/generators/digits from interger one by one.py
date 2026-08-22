def s(x):
    for i in str(x):
        yield int(i)
s1=s(123456)
for i in s1:
    print(i)
