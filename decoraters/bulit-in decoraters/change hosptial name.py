class Hosptial:
    hosptial_name="yashodha"
    @classmethod
    def change_hospital(cls,new_name):
        cls.hosptial_name=new_name
        return new_name
h1=Hosptial()
print(h1.change_hospital("aims"))