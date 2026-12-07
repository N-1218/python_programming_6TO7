class Student:
    def add(self,a,b):
        return a+b
    
    def add(self, a,b,c):
        return a+b+c
    
obj=Student()
print(obj.add(10,20))
print(obj.add(10,20,30))    