from abc import ABC,abstractmethod

class Parent(ABC):
    @abstractmethod
    def display(self):
        pass


class Child(Parent):
    def display(self):
        print("child class")

c=Child()
c.display()
# p=Parent()
# p.display()    