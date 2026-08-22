class MovieTicket:
    @staticmethod
    def ticket_price(age):
        if age<12:
            return (100)
        elif age>12 or age<60:
            return (200)
        elif age<60:
            return (150)
m1=MovieTicket()
print(m1.ticket_price(50))
