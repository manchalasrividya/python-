class BankAccoun:
    bank_name="sbi"
    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        return self.balance
    @classmethod
    def change_bank(cls,new_name):
        cls.bank_name=new_name
        return new_name
    @staticmethod
    def validate_amount(amount):
        if amount>0:
            return True
        else:
            return False
b1=BankAccoun("vidya",500)
print(b1.deposit(200))
print(b1.change_bank("axis"))
print(b1.validate_amount(200))
