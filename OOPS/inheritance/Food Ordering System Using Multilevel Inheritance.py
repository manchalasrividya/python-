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

