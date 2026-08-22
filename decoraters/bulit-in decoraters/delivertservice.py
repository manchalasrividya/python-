class DeliveryService:
    @staticmethod
    def delivery_charge(amount):
        if amount<=500:
            return "Free Delivery"
        else:
            return 50
d1=DeliveryService()
print(d1.delivery_charge(501))
