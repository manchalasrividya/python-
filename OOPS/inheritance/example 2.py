class Users:
    def __init__(self,us,psd,name,mail,phno):
        self.us=us
        self.psd=psd
        self.name=name
        self.mail=mail
        self.phno=phno
    def login(self):
        return("logined")
    def logout(self):
        print("loggedout")
class Swiggy(Users):
    pass
s1=Swiggy("vidya","vidya123","vidya","vidya@123",45678)
print(s1.login())
s1.logout()
