class Cab:
    def calc(self,dis,vech):
        m=0
        if vech=="Bike":
            m=34+(dis*4)
        elif vech=="auto":
            m=50+(dis*10)
        elif vech=="car":
            m=60+(dis*30)
        else:
            m=70+(dis*20)
        return m
class Uber(Cab):
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def menu(self):

        print("Bike 60rs +Tax")
        print("auto 120rs + Tax")
        print("car 200rs +tax")

    def Booking(self):
        self.menu()
        print("1.Bike 2.Auto 3.Car")
        user=input("choose the vechical: ")
        self.v_booked="Bike" if user==1 else "Auto" if user==2 else "car"
        self.dis= int(input("enter the distance:  "))
        self.billing()
    def billing(self):
        bill=self.calc(self.dis,self.v_booked)
        bill+=bill*0.1
        if bill >1000:
            bill-=bill*0.15
        print(f"ur bill {bill} ")

class Ola(Cab):
    def menu(self):

        print("1. Bike")
        print("2. Auto")
        print("3. Car")

    def booking(self):
        self.menu()
        vech = input("Enter vehicle: ")
        self.dis=int(input("enter distance"))


        self.amount = self.calc(self.dis,vech)
        print("Fare:", self.amount)

        self.billing()

    def billing(self):
        gst = self.amount * 12 / 100
        total = self.amount + gst

        if total > 1500:
            discount = total * 20 / 100
            total = total - discount

        print("Ola Bill:", total)
choice = input("Choose Uber or Ola: ")

if choice == "Uber":
    name=input("enter namae: ")
    age=int(input("enter age:"))
    u = Uber(name,age)
    u.Booking()

elif choice == "Ola":
    o = Ola()
    o.booking()

else:
    print("Invalid choice")
