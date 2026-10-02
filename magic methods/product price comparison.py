# Question 2: Product Price Comparison
# Create a class Product with:
# •	attributes: name, price, quantity
# •	method: total_price()
# Implement:
# •	__str__()
# •	__add__() → add total prices of two products
# •	__mul__() → multiply product price by a number
# •	__gt__() → compare which product has greater total value
# •	__eq__() → compare prices
# •	__getattr__() → return "Attribute not found" for missing attributes
# •	__setattr__() → do not allow price less than 0

class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def total_price(self):

        return self.price*self.quantity
    def __str__(self):
        return f"name of product {self.name} and quantity are {self.quantity} and price of item is {self.price}"
    def __add__(self, other):
        return self.total_price()+other.total_price()
    def __mul__(self, other):
        return self.quantity*other
    def __gt__(self, other):
        return self.price<other.price
    def __eq__(self, other):
        return self.price==other.price
    def __getattr__(self, item):
        return "attribute not found"
    def __setattr__(self, key, value):
        if key=="price" and value < 0:
            print("price cannot be negative")
        else:
            object.__setattr__(self,key,value)
p1=Product("soap",50,2)
p2=Product("milk",30,3)
print(p1+p2)
print(p1.color)

