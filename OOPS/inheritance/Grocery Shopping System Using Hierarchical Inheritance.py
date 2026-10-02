class Grocery:
    def __init__(self,items,kg):
        if items=="Rice":
            return
        elif items=="Sugar":
            return
        elif items=="oil":
            return
        else:
            return 0
class Dmart(Grocery):
    def items(self):
        pass
    def shopping(self):
        pass
    def billing(self):
        pass
class Reliance_Smart(Grocery):
    def items(self):
        pass
    def shopping(self):
        pass
    def billing(self):
        pass
choice=input("enter which u want Dmart or Relicance_Smart")
if choice=="Dmart":
    d=Dmart()
    d.shopping()
    d.billing()
else:
    r=Reliance_Smart()
    r.shopping()
    r.billing()

