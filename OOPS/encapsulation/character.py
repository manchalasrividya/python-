class Character:
    def __init__(self,health):
        self.__health=health
        self.max_limit=self.__health
    def damage(self,points):
        if points>0:
            self.__health-=points
        else:
            self.__health=0
    def heal(self,points):
        if 0<points<=self.max_limit:
            self.__health+=points
        else:
            self.__health=self.max_limit
    @property
    def only_points(self):
        return self.__health
c1=Character(150)
c1.damage(80)
print(c1.only_points)
