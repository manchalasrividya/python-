from functools import reduce
n=["vidya","sri","kalyani"]
print(reduce(lambda x,y: x if len(x)>len(y) else y,n))