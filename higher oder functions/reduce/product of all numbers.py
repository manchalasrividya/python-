from functools import reduce
l= [1,2,34,5]
print(reduce(lambda x,y: x*y,l))