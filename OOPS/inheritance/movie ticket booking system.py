class Movie:
    def ticket(self,movie):
        if movie=="hi nanna":
            return 300
        elif movie=="oh baby":
            return 240
        else:
            return 0
class Booking(Movie):
    def movies(self):
        print("hi nanna")
        print("oh baby")
    def selection(self):
        self.movies()
        self.total=0
        movie=input("Enter movie name: ")
        tickets=int(input("Enter no of tickets: "))
        price=self.ticket(movie)
        if price==0:
            print("No movie")
        else:
            self.total=tickets*price
            print(movie,self.total)

    def biling(self):
        extra=30
        self.total+=extra
        print(f"Total Amount: {self.total}")
        
class Customer(Booking):
    pass
c1=Customer()
c1.selection()
c1.biling()