# 3. Create a Vector class that supports:
# • + operator → add coordinates •
# == operator → compare equality
# Show how operator overloading gives natural polymorphism to user-defined classes.
class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self, other):
        k=(self.x+other.x)
        l=(self.y+other.y)
        return k,l
    def __eq__(self, other):
        return self.x==other.x and self.y==other.y
v1=Vector(7,8)
v2=Vector(7,8)
print(v1+v2)
print(v1==v2)