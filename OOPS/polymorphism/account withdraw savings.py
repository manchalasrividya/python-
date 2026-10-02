# 8. Create: • Base Account → withdraw()
# • Subclass SavingsAccount → modifies withdraw()
# • Subclass PremiumSavingsAccount → overrides again but calls parent using super() Show how polymorphism works across multiple levels.
class Account:
    def withdraw(self,amount):
        print(f"{amount} withdraw")
class SavingsAccount(Account):
    def withdraw(self,amount):
        print("saving amount")
        super().withdraw(amount)
class PremiumSavingAccount(Account):
    def withdraw(self,amount):
        print("Premium Saving amount")
        super().withdraw(amount)
l=[Account(),SavingsAccount(),PremiumSavingAccount()]


