class Vechicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def show_vehicle(self):
        return f"vehicle name is {self.brand} and speed of vehicle is {self.speed}"
class Car(Vechicle):
    def __init__(self,brand,speed,fuel_type):
        super().__init__(brand,speed)
        self.fuel_type=fuel_type
    def show_car(self):
        print(self.show_vehicle())
        return f"my fuel_type is {self.fuel_type}"
c1=Car("tata",90,"petrol")
print(c1.show_car())
