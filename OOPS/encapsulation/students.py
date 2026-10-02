# 2. Design a Student class where marks:
# • should always be between 0 and 100
# • should never be set directly Enable updating marks only through a controlled method that performs range checks.
# Demonstrate: • trying to assign marks manually
# • why encapsulation protects invalid states

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=0
        self.marks=marks
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks
        else:
            print("invalid marks")
s1=Student("vidya",99)
print(s1.marks)
s1.marks=105
print(s1.marks)