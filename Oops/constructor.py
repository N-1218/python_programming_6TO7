class Student:
    name=""
    marks=0
    # def __init__(self):
    #     print("constructor is called")
    
    def __init__(self,name,marks,subject):
        self.name=name
        self.marks=marks
        self.subject=subject
        print("constructor is called")

cls=Student("chaitanya",100,"python")
# cls.name="satyam"
# cls.marks=100
# print(cls.name)
# print(cls.marks)    