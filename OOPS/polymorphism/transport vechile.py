# Q4. Create a base class Transport with move()
# and derived classes Bus and Bike that override it but also call the parent implementation using super().
# Show the combination of reuse + custom behavior

class Transport:
    def move(self):
        print("moving",end=" ")
class Bus(Transport):
    def move(self):
        super().move()
        print("bus")
class Bike(Transport):
    def move(self):
        super().move()
        print("Bike")
b=Bus()
b.move()
b2=Bike()
b2.move()
