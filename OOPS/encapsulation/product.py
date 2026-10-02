class Product:
    def __init__(self,price,discount):
        self.__price=price
        self.__discount=discount
    @property
    def cost(self):
        return self.__price
    @cost.setter
    def cost(self,nc):
        if nc>0:
            self.__price=nc
    @property
    def offer(self):
        return self.__discount
    @offer.setter
    def cost(self,no):
        if 0<=no<=0.7:
            self.__discount=no
    def __finial_cost(self):
        fc=self.cost*(1-self.offer)
        return fc
    @property
    def finial_price(self):
        return self.__finial_cost
p1=Product(1500,0.2)
print(p1.finial_price)