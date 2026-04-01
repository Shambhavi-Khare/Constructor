class Employee():
    language="Python" # this is an class attribute
    salary=1200000
    def _init_(self,name,language ,salary):# dunder method which is automatically called
        self.name=name
        self.language=language
        self.salary=salary
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language} . This is {self.salary}")
    @staticmethod
    def greet():
        print("Good morning")

Shubhi = Employee("shubhi","Javascript",150000)
#Shubhi.name="shubhi"
print(Shubhi.name,Shubhi.salary)

#preeti=Employee()