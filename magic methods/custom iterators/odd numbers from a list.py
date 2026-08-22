class Odd:
    def __init__(self,o=[]):
        self.o=o
        self.i=0
        self.s=[]
    def __iter__(self):
        return self
    def __next__(self):
        for i in range(self.i,len(self.o)):
            self.i+=1
            if self.o[i]%2==1:
                return self.o[i]
        raise StopIteration
o1=Odd([1,2,3,4,5,6])
for i in o1:
    print(i)
