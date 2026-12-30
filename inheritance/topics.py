#Base class: a class whisch inherits its property to another is called base c;ass or parent class
#Derived class: a class i which properties are inherited called as derived or child class 

           #    types of inheritance
""" 1.single inheritance """ 

"""class college:
    def college_name(self):
        print("modern college")

class student(college):
    def student_info(self):
        print("name:  prashant jha")
        print("branch: cse")

obj = student"""


"""2.Multilevel inheritance"""

"""class college:
    def college_name(self):
        print("sipna coet")

class student(college):
    def student_info(self):
        print("Name:  sarvesh warghane")
        print("Branch: AIDS")

class exam(student):
    def subject(self):
        print("subject1:  sac")
        print("subject2:  cod")
        print("subject3:  c")
obj = exam()
obj.college_name()
obj.student_info()
obj.subject()
"""

"""3. multiple inheritance"""

class subjmarks:
    math = int(input("enter paper marks of math: "))
    de = int(input("enter paper marks of de: "))
    c = int(input("enter marks of c: "))
    english = int(input("enter paper marks of english: "))

class practmarks:
    cpract = int(input("enter practical marks of c language: "))

class result(subjmarks, practmarks):
    def total(self):
        # print("if student pass in both subject and practical paper then pass")
        if self.math >= 40 and self.de >= 40 and self.c >= 40 and self.english >= 40 and self.cpract >= 20:
            print("pass")
        else:
            print("fail")

obj = result()
obj.total()
