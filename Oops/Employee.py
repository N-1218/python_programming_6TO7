from abc import ABC,abstractmethod 
class Company(ABC):
    c_name="tech"
    c_id=1234433
    @abstractmethod
    def info(self):
        pass

class Employee(Company):
    def info(self):
        print("Company name is ",self.c_name)   
        print("Company id ",self.c_id) 

employee=Employee()
employee.info()
