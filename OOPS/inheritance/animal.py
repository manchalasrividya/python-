class Animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        return "Animal is eating"
class Dog(Animal):
    def __init__(self,name):
        super().__init__(name)
    def bark(self):
        print(super().eat())

        return "Dog is barking"
d1=Dog("shivani")
print(d1.bark())
# print()