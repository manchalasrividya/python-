from abc import ABC,abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Circle(Shape):
    def area(self):
        r=int(input("radius "))
        print((22/7)*r**2)
    def perimeter(self):
        r=int(input("radius"))
        print(2*(22/7)*r)

class Rectangle(Shape):
    def area(self):
        l=int(input("l"))
        b=int(input("b"))
        print(l*b)
    def perimeter(self):
        l = int(input("l"))
        b = int(input("b"))
        print((2)*(l+b))
c1=Circle()
r1=Rectangle()
c1.area()
c1.perimeter()

r1.area()
r1.perimeter()
