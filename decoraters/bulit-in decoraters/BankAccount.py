class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,amount):
        self.balance=amount+self.balance
        return self.balance
b1=BankAccount("vidya",500)
print(b1.deposit(300))
