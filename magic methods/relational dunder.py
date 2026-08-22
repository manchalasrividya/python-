# Create a class Temperature(celsius).
# Implement all six relational dunders (__lt__, __le__, __gt__, __ge__, __eq__, __hash__).
# Sort a list of Temperature objects and store them in a set. Verify: Temperature(100) > Temperature(50) is True.
class Temperature:
    def __init__(self,celsius):
        self.celsius=celsius
    def __lt__(self, other):
         return self.celsius < other.celsius
    def __le__(self, other):
        return self.celsius <= other.celsius
    def __gt__(self, other):
        return self.celsius > other.celsius
    def __ge__(self, other):
        return self.celsius >=other.celsius
    def __eq__(self, other):
        return self.celsius==other.celsius
    def __hash__(self):
        return self.celsius

    def __repr__(self):
        return f"Temperature({self.celsius})"


t1=Temperature(40)
t2=Temperature(40)
t3=Temperature(60)
t4=Temperature(100)
print(t1<t2)
print(t1>t2)
print(t1==t2)
l = [t1, t2, t3]
print(sorted(l))

s = {t1, t2, t3, t4}
print(s)
