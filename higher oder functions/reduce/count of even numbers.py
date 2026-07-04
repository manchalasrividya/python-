from functools import reduce
n=[1,2,34,4,5]

k=list(filter(lambda x:  x%2==0 ,n))
print(reduce(lambda acc,x: acc+1, k, 0 ))