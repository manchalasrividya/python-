# Create a class Book with:
# •	attributes: title, author, pages
# •	method: reading_time()
# Assume 1 page takes 2 minutes.
# Implement:
# •	__str__()
# •	__add__() → add pages of two books
# •	__floordiv__() → divide pages by number of days
# •	__gt__() → compare books based on pages
# •	__eq__() → compare books based on title
# •	__getattr__() → return custom message for missing attribute
# •	__setattr__() → title cannot be empty and pages must be positive


class BookObject:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def reading_time(self):

        return self.pages*2
    def __str__(self):
        return f"time taken to cover {self.author}"
    def __add__(self, other):
        return self.pages+other.pages
    def __floordiv__(self, other):
        return self.pages//other
    def __gt__(self, other):
        return self.pages>other.pages
    def __eq__(self, other):
        return self.pages==other.pages
    def __getattr__(self, item):
        return f"{item} attribut does not exist"
    def __setattr__(self, key, value):
        if key =="title":
            if value =="":
             raise ValueError("title canot be empty")


        if key =="pages":
           if value <=0:
               raise ValueError("pages must be positive")
        object.__setattr__(self,key,value)
b1 = BookObject("Python Basics", "John", 200)
b2 = BookObject("Python Advanced", "David", 300)
print(b1)
print("Reading time:", b1.reading_time(), "minutes")
print("Total pages:", b1 + b2)
print("Pages per day:", b1 // 10)
print("b1 has more pages:", b1 > b2)
print("Same title:", b1 == b2)
print(b1.price)