'''
# Create a class Temperature to convert Celsius to Fahrenheit. 

class Temp:
    def __init__(self):
        self.celsius=int(input("Enter Celsius dig : "))
        self.fahrenheit=0
    
    def convert_foren(self):
        self.fahrenheit=(9/5)*self.celsius+32

    def show(self):
        print(f"Celsius = {self.celsius} & Fahrenheit ={self.fahrenheit}")

t=Temp()
t.convert_foren()
t.show()
'''

'''
# Create a class with __str__() method.

class Student:
    def __init__(self):
        self.subject=[]
        self.name=input("Enter Your name :")
        self.sub=int(input("How Much subject in your class : "))
        self.marks=int(input("Enter Your Total Marks :"))
        if self.marks<0 or self.marks>(100*self.sub):
            print("Invalid Marks")
        

    def get_sub(self):
        for i in range(self.sub):
            sub=input("Enter your subject Name :")
            self.subject.append(sub)

    def __str__(self):
        return (f"Studnet Name : {self.name} , Student Marks : {self.marks}")

    def __len__(self):
        return len(self.subject)
        

s=Student()
s.get_sub()
print(s)
print("Total subjent : ",len(s))
print(s.subject)
'''

class Book:
    def __init__(self,novel,page):
        self.novel=novel
        self.page=page

    def __add__(self,other):
        total=self.page+other.page
        return Book("all Book",total)

    def __str__(self):
        return str(self.page)

b1=Book("indian",300)
b2=Book("ramayan",500)
b3=Book("mahabharat",300)
b4=Book("ved",500)

print(b1+b2+b3+b4)














