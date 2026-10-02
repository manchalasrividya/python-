# 3. Create a SecureFile class that:
# • stores content privately • provides a method read(password)
# • refuses access if the password is incorrect
# • logs an "Unauthorized attempt" internally (cannot be accessed from outside)

class SecureFile:
    def __init__(self,content,password):
        self.__content=content
        self._password=password
        self.__log=""

    def read(self,password):

        if password==self._password:
            return self.__content
        else:
            self.__log="unauthorized attempt"
            return "access denied"
    def show_log(self):
        return self.__log
s1=SecureFile("hhh",1234)
# print(s1.read(1234))
print(s1.read(9876))
print(s1.show_log())
