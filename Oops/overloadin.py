# 

class Company:
    def display_info(self):
        print("Tech")

class Employee(Company):
    def display_info(self):
        super().display_info()
        print("Employee")

    def display(self):
        print("display function")    

emp=Employee()
emp.display_info()