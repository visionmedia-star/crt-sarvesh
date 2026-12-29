# class new:
#     def __init__(self):
#         self.a = 10

# obj1 = new()
# obj2 = new()
# obj3 = new()
# obj1.a = 20
# obj2.a = 30
# obj3.a = 40
# print(obj1.a)  # Output: 20
# print(obj2.a)  # Output: 30
# print(obj3.a)  # Output: 40,



#static variable does not depend on object, it is common for all objects of class
# class new:
#     a=10

#     def __init__(self):
#         self.name="sarvesh"

# obj1 = new()
# obj2 = new()
# obj3 = new()
# new.a = 50
# print(new.a)
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)



# class college:
#     collegename= "modern college"
#     def __ini__(self):
#         self.studentname = "sarvesh"

# princiople = college()
# teacher = college()
# accountant = college()
# print("principle=",principle.collegename,"....",principle.studentname)
# print("teacher =",teacher.collegename,"....",teacher.studentname)
# print("")


#  static method
# class student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)

#     @staticmethod
#     def contact_detail(mobile_no, roll_no):
#         print("your contact details=",mobile_no,roll_no)

# student.get_personal_detail("sarvesh", "warghane")
# student.contact_detail(2345678567, 45678)


# declaring instance variable outside a clss by using object

class student:
    def __init__(self):
        self.s_name ="sarvesh"
        self.s_rollno = 201
    
    def getdata(self):
        self.s_name_mb = 12345678903

obj = student()
obj.getdata()
del obj.s_name_mb
obj.s_branch = "cs"
print(obj.__dict__)