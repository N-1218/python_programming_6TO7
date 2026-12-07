#Constructor Inheritance

class Father():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print("Father Constructor")



class Son(Father):
    def __init__(self,name,age):
        super().__init__(name,age)
        print("Son Constructor")

obj=Son("ss",22)
print(obj.name)
print(obj.age)

