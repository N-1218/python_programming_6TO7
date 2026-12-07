#Multiple Inheritance


class Father():
    def display(self):
        print("Father function")

class Mother():
      def m_display(self):
           print("Mother function")

class Son(Father, Mother):
     def s_display(self):
          super().display()
          super().m_display()
          print("Son Function")


obj=Son()
obj.s_display()          

