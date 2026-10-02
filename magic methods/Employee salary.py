# Create a class Employee with:
# •	attributes: name, salary
# •	method: annual_salary()
# Implement:
# •	__str__()
# •	__add__() → add salaries of two employees
# •	__mul__() → calculate salary after multiplying by months
# •	__ne__() → check if salaries are not equal
# •	__le__() → check if one salary is less than or equal to another
# •	__getattribute__() → log every attribute access
# •	__setattr__() → salary cannot be below 10000



class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def annual_salary(self):
        return self.salary*12
    def __str__(self):
        return f"my name is {self.name} and salary {self.salary}"
    def __add__(self, other):
        return self.annual_salary()+other.annual_salary
    def __mul__(self, other):
        return self.annual_salary()*other.annual_salary()
    def __ne__(self, other):
        return self.annual_salary()!=other.annual_salary()
    def __le__(self, other):
        return self.annual_salary()<=other.annual_salary()
    def __getattribute__(self, item):
        print(f"{item} is accessed")
        return object.__getattribute__(self,item)
    def __setattr__(self, key, value):
        if key=="salary" and value<10000:
            print("less salary")

        object.__setattr__(self,key,value)
e1=Employee("vidya",200000)
e2=Employee("nandhu",8000)
print(e2.annual_salary())