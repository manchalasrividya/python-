class Positive:
    def __init__(self,p=[]):
        self.p=p
        self.s=0
    def __iter__(self):
        return self
    def __next__(self):
        for i in range(self.s,len(self.p)):
            self.s += 1
            if self.p[i]>0:
                return self.p[i]
        raise StopIteration
p=Positive([1,3,4,5,-7,-9])
for i in p:
    print(i)