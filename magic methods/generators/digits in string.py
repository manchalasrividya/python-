def fun(x):
    for i in x:
        if i.isdigit():
            yield i
w=fun("sr567")
print(next(w))
print(next(w))
