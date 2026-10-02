# Create a class BankAccount with:
# 	attributes: account_holder, balance
# 	instance method: deposit(amount)
# 	instance method: withdraw(amount)
# Implement these magic methods:
# 	__str__() → display account details
# 	__add__() → add balances of two accounts
# 	__sub__() → subtract balances
# 	__eq__() → compare if two accounts have same balance
# 	__lt__() → check which account has lower balance
# 	__getattribute__() → print a message whenever an attribute is accessed
# 	__setattr__() → prevent setting negative balance

class Bankaccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,amount):
        if amount>=0:
            self.balance=self.balance+amount
            return self.balance
        else:
            return "invalid amount"
    def withdraw(self,amount):
        if 0<amount<=self.balance:
            self.balance-= amount
        else:
            return "in sufficient balance"

    def __str__(self):
        return f"{self.account_holder}:{self.balance}"
    def __add__(self, other):
        return self.balance+other.balance
    def __sub__(self, other):
        return self.balance-other.balance
    def __eq__(self, other):
        return self.balance==other.balance
    def __getattribute__(self,name):
        print(f"{name} is accessing")
        return super().__getattribute__(name)
b1=Bankaccount("vidya",700)
b2=Bankaccount("lasya",900)
print(b1>b2)
