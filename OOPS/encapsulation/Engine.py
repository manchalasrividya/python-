# Create: • An Engine class with private state like temperature
# • A Car class that uses an Engine but should:
# o Not allow users to manipulate engine temperature
# o Only expose methods like start_car() or cool_engine()
from turtledemo.penrose import star


class Engine:
    def __init__(self):
        self.__temp=25
    @property
    def tem(self):
        return self.__temp
    @tem.setter
    def tem(self,nt):
        if 0<=nt<=100:
            self.__temp=nt
        else:
            self.__temp=100


class Car:
    def __init__(self):
        self.__engine=Engine()
        self.start=False
    def display(self):
        print(f"car {'star' if self.start else 'off'}")
        print(f"engine temperature: {self.__engine.tem}")

    def start_car(self):
        if not self.start:
            self.start=True
            self.__engine.tem+=50
        self.display()
    def stop_car(self):
        if self.start:
            self.start=False
            self.__engine.tem-=20
        self.display()


    def cool_engine(self):
        self.__engine.tem-=30
        self.display()
    
e1=Car()
e1.start_car()
e1.cool_engine()


