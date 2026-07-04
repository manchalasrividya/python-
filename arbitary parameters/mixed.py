def mixed(*args,**kwargs):

    a = input("enter ur name:")
    b = input("enter ur branch:")

    print(f"my name is {a} i am from {b}, {args},{kwargs} ")
args = input().split()

kwargs = input()
mixed(args,kwargs)