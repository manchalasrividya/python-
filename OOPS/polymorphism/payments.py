# 6. Design: • Base class Payment with process(amount)
# • Subclass CreditCardPayment adds process(amount, card_type)
# Demonstrate what happens when overriding with different signatures and how Python handles it.

class Payments:
    def process(self,amount):
        print(f"{amount} paid")
class CreditCardPayment(Payments):
    def process(self,amount,card_type):
        print(f"using {card_type} payment is done")
        super().process(amount)
c1=CreditCardPayment()
# c1.process(1000)
c1.process(10000,"debit")
