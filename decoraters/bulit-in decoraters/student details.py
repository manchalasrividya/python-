class Students:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def display_details(self):
        print(f" name:{self.name}\n age:{self.age}\n marks:{self.marks}")
s1=Students("vidya",22,99)
s1.display_details()
