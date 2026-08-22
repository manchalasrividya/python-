# create a custom iterator that returns vowels from the given string
class Vowels:
    def __init__(self,s):
        self.s=s
        self.index=0
    def __iter__(self):
        return self
    def __next__(self):
        while self.index<len(self.s):
            r=self.index
            self.index+=1
            
            if self.s[r] in "aeiouAEIOU":
                return self.s[r]
        else:
            raise StopIteration
v1=Vowels("vidya")
for i in v1:
    print(i)