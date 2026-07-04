def multiply_all(*args):
    product = 1
    for i in args:
        product = i*product
    return product
print(multiply_all(2,3,4))