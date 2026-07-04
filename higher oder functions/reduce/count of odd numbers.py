from functools import reduce
l=[1,2,3,45,5]
print((reduce(lambda x,y: x+y, map(lambda x : 1 if x%2==1 else 0,l ),0)))