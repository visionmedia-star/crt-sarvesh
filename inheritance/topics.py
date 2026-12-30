#Base class: a class whisch inherits its property to another is called base c;ass or parent class
#Derived class: a class i which properties are inherited called as derived or child class 

           #    types of inheritance
""" 1.single inheritance """ 

class college:
    def college_name(self):
        print("modern college")

class student(college):
    def student_info(self):
        print("name:  prashant jha")
        print("branch: cse")

obj = student