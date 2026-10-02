class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance=self.balance-amount
        else:
            print("insufficient balance")
    def __str__(self):
        return f"my account {self.account_holder} and {self.balance}"
    def __add__(self, other):
        return self.balance+other.balance
    def __sub__(self, other):
        return self.balance-other.balance
    def __eq__(self, other):
        return self.balance==other.balance
    def __lt__(self, other):
        return self.balance<other.balance
    def __getattribute__(self, item):
        print(f"{item} is accessed")
        return object.__getattribute__(self,item)
    def __setattr__(self, key, value):
        if key=="balance" and value<0:
            print("Negative balance is not allowed")


        else:
            object.__setattr__(self,key,value)
b1=BankAccount("vidya",20)
b2=BankAccount("pooja",500)

print(b1)
print(b2)

b1.deposit(100)
print(b1)

b1.withdraw(50)
print(b1)

print(b1+b2)
print(b2-b1)
print(b1==b2)
print(b1<b2)

b1.balance=-100
