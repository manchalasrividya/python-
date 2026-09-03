class A:
    def m1(self):
        print("hello")
class B(A):
    def m1(self):
        print("b class")
b1=B()
b1.m1()

