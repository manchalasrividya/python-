class Even:
    def __init__(self,e=[]):
        self.e=e
        self.i=0
        self.s=[]
    def __iter__(self):
        return self
    def __next__(self):
        for i in range(self.i,len(self.e)):
            self.i +=1
            if self.e[i]%2==0:
                return self.e[i]
        raise StopIteration
e1=Even([1,2,3,4,5,6])
for i in e1:
    print(i)