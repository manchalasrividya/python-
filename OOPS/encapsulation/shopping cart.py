# 8. Create a ShoppingCart class where:
# • items are stored privately
# • users cannot directly modify item list
# • only add/remove methods are allowed
# • provide a method to get a safe copy of the cart items (not direct reference to internal list)


class ShoppingCart:
    def __init__(self):
        self.__items.append(item)
        


    @property
    def additems(self):

        return self.__items
    @additems.setter
    def additems(self,item):
        if item>0:
            self.__items+=item

    @property
    def removeitems(self):
        return self.__items
    @removeitems.setter
    def removeitems(self,nr):
        self.__items-=nr
    def display(self):
        print(f"additems {}")