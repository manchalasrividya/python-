# 7. Create: • Class Sorter with change(strategy) method.
# Separate strategy classes: BS, MS, QS, each implementing a different logic method.
# Demonstrate how polymorphism can be achieved without inheritance by using interchangeable strategy objects.
class Sorter:
    def change(self,strategy):
        strategy.logic()
class BS(Sorter):
    def logic(self):
        print("bubble sort")
class MS(Sorter):
    def logic(self):
        print("megre sort")
class QS(Sorter):
    def logic(self):
        print("quick sort")
s=Sorter()
l=[BS(),MS(),QS()]
for i in l:
    s.change(i)