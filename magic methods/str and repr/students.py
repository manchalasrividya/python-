# Create a class Student with:
# 	attributes: name, marks
# 	method: grade()
# Implement:
# 	__str__()
# 	__add__() → add marks of two students
# 	__truediv__() → divide marks by a number
# 	__ge__() → check if one student scored greater than or equal to another
# 	__lt__() → check if one student scored less
# 	__getattribute__() → track attribute access
# 	__setattr__() → marks must be between 0 and 100

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#
#     def grade(self):
#         if self.marks >= 90:
#             return "A"
#         elif self.marks >= 75:
#             return "B"
#         elif self.marks >= 60:
#             return "C"
#         else:
#             return "D"
#
#     def __str__(self):
#         return f"Name: {self.name}, Marks: {self.marks}"
#
#     def __add__(self, other):
#         return self.marks + other.marks
#
#     def __truediv__(self, number):
#         return self.marks / number
#
#     def __ge__(self, other):
#         return self.marks >= other.marks
#
# s1 = Student("Vidya", 80)
# s2 = Student("Rahul", 70)
#
# print(s1)
# print(s1.grade())
#
# print(s1 + s2)
# print(s1 / 2)
#
# print(s1 >= s2)


# Q1 — Basic __str__()
#
# Create a class Student with:
#
# name
# marks
# Implement __str__() to return:
# Student: Vidya, Marks: 85
#
# Create one object and print it using print().

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def __str__(self):
#         return f"name:{self.name}, marks:{self.marks}"
# s1=Student("vidya",89)
# print(s1.__str__())

# Q2 — __str__() and __repr__()
# Create a class Book with:
# title
# author
# Implement:
# __str__() → "Python Basics by Guido"
# __repr__() → "Book('Python Basics', 'Guido')"

# class Book:
#     def __init__(self,tittle,author):
#         self.title=tittle
#         self.author=author
#     def __str__(self):
#         return f"{self.title} basic is by {self.author}"
#     def __repr__(self):
#         return f"{self.title} Basics {self.author}"
# b1=Book("Python","Guido")
# print(b1.__str__())
# print(b1.__repr__())

# Q3 — Difference between str() and repr()
# Create a class Employee with:
# name
# salary
# Implement both methods:
# __str__()
# __repr__()
# Make __str__() show a user-friendly message and __repr__() show a developer-friendly representation.
# Then test:
# print(e1)
# print(str(e1))
# print(repr(e1))

# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def __str__(self):
#         return f"my {self.name} is salary is {self.salary}"
#     def __repr__(self):
#         return f"name:{self.name}\nsalary:{self.salary}"
# e1=Employee("vidya",500000)
# print(e1.__str__())
# print(e1.__repr__())

# class Inventory:
#     def __init__(self):
#         self.items=[]
#     def add(self,items):
#         self.items.extend(items)
#     def __str__(self):
#         return f"items:{self.items}\n total:{len(self.items)}"
#     def __repr__(self):
#         return f"Inventory({self.items})"
# i1=Inventory()
# i2=Inventory()
# i3=Inventory()
# i1.add(["milk,cake"])
# i2.add(["bread","maaza","frooti"])
# i3.add(["apple","banana"])
# print(i1)
# l=[i1,i2,i3]
# print(l)