# file=open("student.txt","w")
# file.write("welcome to tech ")
# file.close()

# data=open("student.txt","r")
# s=data.read()
# print(s)
# data.close()


# s=open("student.txt","r")
# a=s.readline()
# print(a)
# s.close()


# s=open("student.txt","r")
# a=s.readlines()
# print(a)
# s.close()

# with open("Employee.txt","w")as file:
#     file.write("Congniznt")

# with open("Employee.txt","r") as file:
#     a=file.read()
#     print(a)


# import os
# os.remove("student.txt")


#Pointer methods
# tell()
# seek()

# with open("Employee.txt","r") as file:
#     print(file.tell())
#     data=file.read(6)
#     print(data)
#     print(file.tell())


# with open("Employee.txt","r")as file:
#     file.seek(6)
#     data=file.read()
#     print(data)

# import os
# if os.path.exists("stuent.txt"):
#     print("File Exist")
# else:
#     print("File does not exist")    


# level-2
with open("emp.txt","w")as file:
    file.write("sfteywusj bdewdjb")

with open("emp.txt","rc")as f:
    content=f.read()    
    word=content.split()
    print("total word",len(word))


f.seek(0)
lines=f.readlines()
print("total lines",len(lines))