#2. Employee Salary System Create an Employee class with:
# • emp_name  • salary • display_details()
# Create a Manager class that inherits Employee and adds a bonus(). Display the total salary.
class Employee:
    def __init__(self,emp_name,salary):
        self.emp_name=emp_name
        self.salary=salary
    def display_details(self):
        return f"emp_name:{self.emp_name}\nsalary:{self.salary}"
class Manager(Employee):
    def bonus(self):
        t=self.salary+self.salary*5/100
        return t
m1=Manager("vidya",500)
print(m1.display_details())
print(m1.bonus())