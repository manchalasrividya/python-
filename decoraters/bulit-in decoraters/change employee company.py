class Employee:
    company="Infosys"
    # def __init__(self):
    #     # self.name=name
    @classmethod
    def _company(cls,new_company):
        cls.company=new_company
        return cls.company

e1=Employee()
print(e1._company("tcs"))

