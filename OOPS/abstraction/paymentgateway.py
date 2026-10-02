from abc import ABC ,abstractmethod
class PaymentGateway(ABC):

    @abstractmethod
    def authenticate(self):
        pass
    @abstractmethod
    def pay(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
class UPIPayment(PaymentGateway):
    def authenticate(self):
        print("payment is done using upi")
    def pay(self,amount):
        print(f"{amount} is done payment by upi")
    def refund(self,amount):
        print(f"{amount} is refunded by upi" )
class CardPayment(PaymentGateway):
    def authenticate(self):
        print("payment is done by card")
    def pay(self,amount):
        print(f"{amount} is payed by card")
    def refund(self,amount):
        print(f"{amount} is refund ")
l=[UPIPayment(),CardPayment()]
for i in l:
    i.authenticate()
    i.pay(100)
    i.refund(50)