#Write a custom iterator that prints numbers from 1 to N.

class Numbers:
    def __init__(self,stop):
        self.start=1
        self.stop=stop
    def __iter__(self):
        return self
    def __next__(self):
        if self.start < self.stop:
            v=self.start
            self.start+=1
            return  v
        else:
            raise StopIteration
n=Numbers(5)

for i in n:
    print(i)

