# Question 4: Rectangle Area Comparison
# Create a class Rectangle with:
# •	attributes: length, breadth
# •	method: area()
# Implement:
# •	__str__()
# •	__add__() → add areas of two rectangles
# •	__sub__() → subtract areas
# •	__eq__() → compare areas
# •	__gt__() → check which rectangle has larger area
# •	__getattr__() → handle missing attributes
# •	__setattr__() → length and breadth must be positive
from reprlib import aRepr


class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        a=self.length*self.breadth
        return a
    def __str__(self):
        return (f"area of rectangele for {self.breadth} and {self.length} is {self.length*self.breadth}")
    def __add__(self, other):
        return self.area()+other.area()
    def __sub__(self, other):
        return self.area()-other.area()
    def __eq__(self, other):
        return self.area()==other.area()
    def __gt__(self, other):
        return self.area()>other.area()
    def __getattr__(self, item):
        return "Attribute not found"
    def __setattr__(self, key, value):
        if (key=="length" or key=="breadth") and value<0:
            print("l,b should be +ve")
        else:
            object.__setattr__(self,key,value)
r1=Rectangle(5,6)
r2=Rectangle(8,9)
print(r1.area())
