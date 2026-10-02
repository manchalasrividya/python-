# Question 3: Student Marks
# Create a class Student with:
# •	attributes: name, marks
# •	method: grade()
# Implement:
# •	__str__()
# •	__add__() → add marks of two students
# •	__truediv__() → divide marks by a number
# •	__ge__() → check if one student scored greater than or equal to another
# •	__lt__() → check if one student scored less
# •	__getattribute__() → track attribute access
# •	__setattr__() → marks must be between 0 and 100

class Students:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def grade(self):
        if self.marks>90 and self.marks<100:
            print("A")
        elif self.marks>80 and self.marks<90:
            print("B")
        else:
            print("fail")

    def __str__(self):
        return f"my name is {self.name} and i got {self.marks} "
    def __add__(self, other):
        return self.marks+other.marks
    def __truediv__(self, other):
        return self.marks/other
    def __ge__(self, other):
        return self.marks>=other.marks
    def __lt__(self, other):
        return self.marks<other.marks
    def __getattribute__(self, item):
        print(f"{item} is accessed")
        return object.__getattribute__(self,item)
    def __setattr__(self, key, value):
        if key=="marks" and (value<0 or value>100):
            print("invalid marks")

        else:
            object.__setattr__(self,key,value)
s1=Students("vidya",99)
s2=Students("pragna",86)
print(s1+s2)
(s1.grade())
s1.marks=-10