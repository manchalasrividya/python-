class Employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary
    def increment_salary(self,amount):
        self.salary=self.salary+amount
        return self.salary
e1=Employee(12,"vidya",10000)
print(e1.increment_salary(20000))