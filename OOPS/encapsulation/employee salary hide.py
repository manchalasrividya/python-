# 4.Design an Employee class where:
# • salary is hidden
# • outsiders cannot read salary directly
# • use getter method that logs each access attempt
# • provide a method to update salary but only if the new salary is higher (prevent accidental downgrade)

class Employee:
    def __init__(self,salary):
        self.__salary=salary

        self.log=[]
    @property

    def salary(self):


        self.log.append("salary access attempted")

        return self.__salary
    @salary.setter
    def salary(self,ns):
        if self.__salary<=ns:
            self.__salary=ns
e1=Employee(1000)
e1.salary()
print(e1.salary(120000))