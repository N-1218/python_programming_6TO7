# class Parent():
#     print("Parent 1")
# class Child1(Parent):
#     print("CHild 1")

# class Childs2(Parent):
#     print("child 2")


# obj=Childs2()   

class Company():
    company_name="tech"
    def display(self,company_name):
        self.company_name=company_name  
       
class Employee1(Company):
    e_name=None
    def e_display(self,e_name):
        self.e_name=e_name
        super().display(self.company_name)
        print("employee name is ", self.e_name)
        print("company name is ", self.company_name)

class Employee2( Employee1):
    def e2_display(self,ename):
        super().e_display(ename)

class Employee3(Employee2):
    def e3_display(self,ename):
        super().e2_display(ename)


    
emp=Employee3()
emp.e3_display("sakshi")

# obj=Employee1()
# obj.e_display("sonal")

