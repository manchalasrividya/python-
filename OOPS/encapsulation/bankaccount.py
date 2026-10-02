# #  1.  Create a BankAccount class that stores:
# # • account number • balance (should not be directly modifiable)
# # You must: 1. Make the balance attribute inaccessible from outside.
# # 2. Provide functions to deposit/withdraw that validate the amount.
# # 3. Prevent withdrawal if balance becomes negative.
# # 4. Show what happens if someone tries to modify balance directly and why encapsulation prevents it.

class BankAccount:
    def __init__(self, accountnumber, pin):
        self._accountnumber = accountnumber
        self.__balance = 400
        self.pin = pin

    def check_pin(self):
        pin = int(input("Enter PIN: "))
        if pin == self.pin:
            return True
        return False

    @property
    def balance(self):
        if self.check_pin():
            return self.__balance
        else:
            return "Invalid PIN"

    def deposit(self, amount):
        if self.check_pin():
            if amount > 0:
                self.__balance += amount
                return self.__balance
            else:
                return "Invalid amount"
        else:
            return "Invalid PIN"

    def withdraw(self, amount):
        if self.check_pin():
            if amount > 0:
                if amount <= self.__balance:
                    self.__balance -= amount
                    return self.__balance
                else:
                    return "Insufficient balance"
            else:
                return "Invalid input"
        else:
            return "Invalid PIN"


b1 = BankAccount(1234, 9876)

print("Balance:", b1.balance)

print("After deposit:", b1.deposit(500))

print("After withdrawal:", b1.withdraw(200))

b1.__balance = 10000

print("After direct modification attempt:", b1.balance)