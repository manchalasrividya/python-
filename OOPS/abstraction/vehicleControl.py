from abc import ABC,abstractmethod
class VehicleControl(ABC):
    @abstractmethod
    def accelerate(self):
        pass
    @abstractmethod
    def brake(self):
        pass
    @abstractmethod
    def steer(self):
        pass
class CarControl(VehicleControl):
    def accelerate(self):
        print("car accerated ")
    def brake(self):
        print("car got brake")
    def steer(self):
        print("car have steer")
class BikeControl(VehicleControl):
    def accelerate(self):
        print("bike accerated ")
    def brake(self):
        print("bike got brake")
    def steer(self):
        print("bike have steer")
class TruckControl(VehicleControl):
    def accelerate(self):
        print("truck accerated ")
    def brake(self):
        print("truck got brake")
    def steer(self):
        print("truck have steer")
l=[CarControl(),BikeControl(),TruckControl()]
for i in l:
    i.accelerate()
    i.brake()
    i.steer()