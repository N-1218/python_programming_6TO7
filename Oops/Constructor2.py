class TechnoBrilliant:
   def __init__(self, name, course, fees):
      self.name=name
      self.course=course
      self.fees=fees
      print("parameterized Construtcotrs")

vinit=TechnoBrilliant("vinit","python",10000)
satyam=TechnoBrilliant("satyam","java",20000)
chaitanya=TechnoBrilliant("chaitanya","c++",30000)
print(vinit.name)
print(vinit.course)
print(vinit.fees)

