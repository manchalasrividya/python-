#Create a Student class with:
# • Name  • marks • display_marks()
# Create a Result class that inherits Student and
# calculates whether the student has passed or failed.

class Student:
    passmarks=35
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display_marks(self):
        return f"{self.name}\n{self.marks}"
class Result(Student):
    # def __init__(self,name,marks):
    #     super.__init__(name,marks)
    def total(self):
        if self.marks>Student.passmarks:
            return "passed"
        else:
            return "failed"
r1=Result("vidya",89)
print(r1.total())