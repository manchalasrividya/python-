from functools import reduce
p=[1,2,3,45,5,0]
print(reduce(lambda x,y: x if x<y else y,p))