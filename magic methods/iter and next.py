class A:
    def __init__(self,l):
        self.l=l
        self.index=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.index < len(self.l):
            i=self.index
            self.index +=1
            if self.l[i]%2==0:
                return self.l[self.index-1]
        else:
            raise StopIteration
