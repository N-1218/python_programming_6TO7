class Company():
    def display(self):
        print("Technobrilliant")

class Employee(Company):
    def e_display(self):
        print("sakshi")
class Employee1():
    def e2_display(self):
        print("e2")

class Empl3(Employee,Employee1):
     def es_display(self):
        print("es")


obj=Empl3()
obj.es_display()




