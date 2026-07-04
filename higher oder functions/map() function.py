from functools import reduce
l=[5,10,15,20,25,30]
print(reduce(lambda x,y: x+y, filter(lambda x: x%5==0, map(lambda x: x*x,l))))