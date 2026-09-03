class Movie:
    def ticket(self,movie):
        if movie == "oo":
            return 150
        elif movie == "rr":
            return 200
        else:
            return 0

class Booking(Movie):
    def movies(self):
        movies=["oo","rr"]
        print("Available Movies:")
        print("1. oo - ₹150")
        print("2. rr - ₹200")
    def selection(self):
        self.movies()
        total=0
        n=int(input("How many tickets do u want? "))
        for i in range(n):
            movie=input("Enter movie name: ")
            price=self.ticket(movie)
            total+=price





            self.billing(total)

    def billing(self, total):
        print("Ticket Amount:", total)
        print("Booking Charge: ₹30")
        print("Total Amount:", total + 30)

class Customer(Booking):
    pass

obj = Customer()
obj.selection()