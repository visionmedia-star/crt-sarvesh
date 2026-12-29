# class newclass:
#     def __init__(self):  # constructor declaration
#         print("constructor always execute first")
#     def show(self):
#         print("welcome to class level programming")

# obj=newclass()
# obj.show()
# obj1=newclass()


# parameterised constructor
class Hod:
    def __init__(self, name, mobile_no, email):
        self.name = name
        self.mobile_no = mobile_no
        self.email = email
    
    def show(self):
        print("name:", self.name)
        print("mobile_no:", self.mobile_no)
        print("email:", self.email)

obj = Hod("sarvesh", 1234567890, "sarvesh@example.com")
obj.show()