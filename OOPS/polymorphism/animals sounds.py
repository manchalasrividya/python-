# 1.Create a class Animal with make_sound() and derived classes Dog, Cat, Cow that override it.
# Demonstrate polymorphism by iterating over a list of different animal objects and calling make_sound().

class Animal:
    def make_sound(self):
        pass
class Dog(Animal):
    def make_sound(self):
        print("dog say:woof")
class Cat(Animal):
    def make_sound(self):
        print("cat say:meow")
class Cow(Animal):
    def make_sound(self):
        print("cow say:moo")
l=[Dog(),Cat(),Cow()]
for i in l:
    i.make_sound()
