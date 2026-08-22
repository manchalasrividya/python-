# 3.Create an custom iterator that prints the first N even numbers.
class Even:
    def __init__(self,n):
        self.n=n
        self.start=0
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<=self.n:
            v=self.start
            self.start += 1
            if v%2==0:

                return v
            else:
                return self.__next__()
        else:
            raise StopIteration
e=Even(10)
for i in e:
    print(i)


