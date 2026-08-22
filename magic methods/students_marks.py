class Student:
    def __init__(self,i,n,m):
        self.id=i
        self.name=n
        self.marks=m
    def __gt__(self, other):
        return self.marks<other.marks
    def __lt__(self, other):
        return self.marks<other.marks
    def __eq__(self,other):
        return self.marks==other.marks
    def __hash__(self):
        return hash(self.id)
    def __repr__(self):
        return self.name
s1=Student(8,"vidya",100)
s2=Student(10,"nandhu",100)
s3=Student(15,"lasya",99)
# s={s1,s2,s3}
# print(s1==s2)
# print(s1>s2)
# print(s1<s2)
# print(s)
print(s1)