from functools import reduce
sales = [
 {"item": "Pen", "price": 10, "qty": 5},
 {"item": "Bag", "price": 500, "qty": 0},
 {"item": "Book", "price": 120, "qty": 3},
 {"item": "Eraser", "price": 5, "qty": 10},
 ]
print(reduce(lambda x,y: x+y,list(map(lambda x: x["price"]*x["qty"],list(filter(lambda x: x["qty"]>0,sales))))))
#print(list(filter(lambda x: f"{x["item"] }" x["qty"]>0,sales)))
#print(list(map(lambda x: x["price"]*x["qty"] ,l)))

