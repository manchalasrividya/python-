l=list(map(int,input().split(",")))
print(list(map(lambda x: f"{x}:even" if x%2==0 else f"{x}:odd",l)))