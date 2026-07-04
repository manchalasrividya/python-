"""even_number = lambda a: "even" if a%2==0 else "odd"
a = int(input())
print(even_number(a))"""
def even_number(a):
    if a%2 == 0:
        print("even")
    else:
        print("odd")
even_number(5)
