class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __gt__(self, o2):
        return self.x > o2.x  and self.y >o2.y
    def __lt__(self, o2):
        return self.x<o2.x and self.y<o2.y
    def __ne__(self, o2):
        return self.x!=o2.x and self.y!=o2.y
v1=Vector(7,8)
v2=Vector(3,8)
print(v1(x>y))