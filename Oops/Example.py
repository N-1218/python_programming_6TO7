# name="vinit"
# job="developer"
# salary=10000
# print(name)
# print(salary)
# print(job)


# name1="satyam"
# job1="developer"
# salary1=10000
# print(name1)
# print(salary1)
# print(job1)


# name2="chaitanya"
# job2="developer"    
# salary2=10000
# print(name2)    
# print(salary2)
# print(job2)


class Employee:
    name=""
    job=""
    salary=0

    def satyam(self):
        self.name="satyam"
        self.job="developer"
        self.salary=10000
        print(self.name)
        print(self.salary)
        print(self.job)

    def vinit(self):
        self.name="vinit"
        self.job="developer"
        self.salary=10000
        print(self.name)
        print(self.salary)
        print(self.job)

emp=Employee()       
emp.vinit()
emp.satyam()