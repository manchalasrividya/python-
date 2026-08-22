class Voting:
    # def __init__(self,age):
    #     self.age=age
    @staticmethod
    def is_eligible(age):
        if age>=18:
            return "Eligible to vote"
        else:
            return "Not Eligible"
v1=Voting()
print(v1.is_eligible(43))