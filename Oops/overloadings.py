class Dog():
    def display(self):
        print("bark")


class Cat():
    def display(self):
        print("Meowwww")


class Tiger():
    def display(self):
        print("----------")

animal= [Dog(),Cat(),Tiger()]
for i in animal:
    i.display()        

# dog=Dog()
# cat=Cat()
# ti=Tiger()
# dog.display()
# cat.display()
# ti.display()
