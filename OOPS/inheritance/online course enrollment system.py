class Course:
    def fee(self,course):
        if course=="python":
            return 4000
        elif course=="java":
            return 3000
        elif course=="sql":
            return 5000
        else:
            return 0
class Academy(Course):
    def courses(self):
        print("python")
        print("java")
        print("sql")
    def enroll(self):
        self.courses()
        self.total=0

        while True:
            courses = input("enter ur courses:")
            fee=self.fee(courses)
            self.total=self.total+fee
            choice=input("do u want to add another course?:")
            if choice=="no":
                break





    def biling(self):
        print(f"total amount {self.total+100}")
class Student(Academy):
    pass
s1=Student()
s1.enroll()
s1.biling()