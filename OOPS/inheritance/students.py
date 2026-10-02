class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_person(self):
        return f"my name is {self.name} and my age is{self.age}"
class Student(Person):
    def __init__(self,name,age,roll_no):
        super().__init__(name,age)
        self.roll_no=roll_no
    def display_student(self):
        print(self.display_person())
        return f"my rollno is {self.roll_no}"
s1=Student("vidya",21,123)
print(s1.display_student())
