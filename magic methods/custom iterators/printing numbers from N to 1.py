# 2.	Create an custom iterator that prints numbers from N to 1.
class Numbers:
    def __init__(self,start):
        self.start=start
        self.end=1
    def __iter__(self):
        return self
    def __next__(self):
        if self.start >= self.end:
            v=self.start
            self.start -=1
            return v
        else:
            raise StopIteration
n1=Numbers(5)
for i in n1:
    print(i)


