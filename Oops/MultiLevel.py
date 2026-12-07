#Multi-Level Inheritance

class GrandFather():
    def behave(self):
        print("GrandFather Function")

class Father(GrandFather):
    def behave1(self):
        super().behave()
        print("Father Function")


class Son(Father):
    def behave2(self):
        super().behave1()
        print("Son  Function ")                

obj=Son() 
obj.behave2()
