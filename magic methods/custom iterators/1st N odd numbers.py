# 4.Create an custom iterator that prints the first N odd numbers.
class Odd:
    def __init__(self,end):
        self.end=end
        self.start=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<=self.end:
            if self.start % 2 == 1:
                v=self.start
                self.start+=1
                return v
            else:
                self.start += 1
                return self.__next__()
        else:
            raise StopIteration
o=Odd(10)
for i in o:
    print(i)
