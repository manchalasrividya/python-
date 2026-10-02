# Food Ordering System Using Multilevel Inheritance
# Class 1: Restaurant
# • Create a method menu(item) that returns the price of the selected food item.
# Class 2: FoodCourt (inherits Restaurant)
# Create the following methods:
# • display_menu() – Display the available food items.
# • order() – Accept the food item from the user and allow multiple orders.
# • billing() – Display the total bill and add a packing charge of ₹20.
# Class 3: Customer (inherits FoodCourt)
# • Create an object of the Customer class.
# • Call the order() method.
from random import choice


class Restaurant:
    def menu(self,item):
        if item=="pizza":
            return 200
        elif item=="dal":
            return 150
        elif item=="rice":
            return 250
        else:
            return 0
class FoodCourt(Restaurant):
    def display_menu(self):
        print("pizza -- 200/-")
        print("dal -- 150")
        print("rice --250")
    def order(self):
        self.total=0
        self.display_menu()
        while True:
            item=input("Enter items: ")
            price=self.menu(item)
            if price==0:
                print("No item is available")
            else:
                self.total+=price
                print(item,price)
            choice=int(input("enter 1 to exit and any key to continue"))
            if choice==1:
                break

    def biling(self):
        packing=20
        print(f"totalbill is {self.total+packing}")
class Customer(FoodCourt):
    pass
c1=Customer()
c1.order()
c1.biling()

