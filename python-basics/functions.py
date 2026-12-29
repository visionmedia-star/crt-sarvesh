# def arithmatic(val_1,val_2):
#     add = val_1 + val_2
#     sub = val_1 - val_2
#     return add,sub

# val_1= int(input("enter value 1:"))
# val_2= int(input("enter value 2:"))
# # print(arithmatic(val_1, val_2))
# result = arithmatic(val_1, val_2)
# print(result)


""". # how many types of arguments we pass in function
 1. positional argument
 2. keyword argument
 3. default argument
 4. variable length argument/ variable number of arguments.
"""

"""# positional Argument:  """
# def information(firstname, lastname):
#     print(firstname)
#     print(lastname)

# information('sarvesh','warghane')


"""# keyword argument: """
# def information(firstname, lastname):
#     print(firstname)
#     print(lastname)
# firstname = 'sarvesh'
# lastname = 'warghane'
# information(firstname, lastname )

"""#default argument:"""
# def cityname(city='nashik'):
#     print(city)

# cityname('allipur')
# cityname('wardha')
# cityname()


"""# Varible Lenghth Argument"""

def cityname(*name):
    print(name)

cityname('pune','allipur','wardha','belkhed','goa')