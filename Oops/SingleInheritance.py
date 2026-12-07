class Father():
    name=None
    last_name=None
    def display(self,name, last_name):
        self.name=name
        self.last_name=last_name
        print("father name is ",self.name,self.last_name)
        print("Father Class")

class Son(Father):
   def s_display(self , name,last_name):
       self.name=name
       self.last_name=last_name
       super().display("aaa","aa")
       print("son name is ",self.name,self.last_name)
       print("son Class")

obj=Son()
obj.s_display("satyam",obj.last_name)

        
