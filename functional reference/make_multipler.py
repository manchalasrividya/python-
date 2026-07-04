def make_multiplier(multiplier):
    def multiply(number):
        return number * multiplier
    return multiply

num = int(input("Enter a number: "))
triple = make_multiplier(3)
print(triple(num))
