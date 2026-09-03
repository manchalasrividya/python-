class SBI:
    def __init__(self,name,acc_no):
        self.name=name
        self.acc_no=acc_no
        self.balance=1000
    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f"ur  depsited amount is {self.balance}")
    def check_balance(self):
        print(f"ur name is {self.name}")
        print(f"ur acc_no is {self.acc_no}")
        

