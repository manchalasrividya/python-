class Bank:
    def __init__(self,balance,username):
        self.balance=balance
        self.username=username
    def deposit(self,amount):
        self.balance+=amount
        return self.balance
    def withdraw(self,amt):
        self.balance-=amt
        return self.balance
    def check_balance(self):
        return self.balance
class User(Bank):
    def display(self):
        print(f"{self.balance}")
u1=User(500,"NAnd")
u1.display()
u1.deposit(400)
u1.display()
u1.withdraw(400)
u1.display()
    
