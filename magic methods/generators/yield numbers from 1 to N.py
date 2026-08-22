def fun(x):
    for i in range(x+1):
        yield i
gen=fun(10)
for i in gen:

# print(gen)
    print(i)
