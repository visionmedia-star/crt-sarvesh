"""import datetime
date=datetime.datetime.now()
print("It's Now: {:%d-%m-%y %H:%M:%S}".format(date))"""



"""val=[1,2,3,5,5,5,1,2,4,4,6,6,6]
print(val.index(1))
print(val.index(2))
print(val.index(3))
print(val.index(4))
print(val.index(5))
print(val.index(6))"""



#._____________________SQUARE__________________________

"""s=[ i*i for i in range(1,11)]
print(s)
"""

#._____________________calculate power__________________________


"""val=[2**i for i in range(1,6)]
print(val)"""



#._____________________even or not__________________________

"""s=[ i*i for i in range(1,11)]
val2=[i for i in s if i%2==0]
print(val2)"""


#._____________________dictionary comprehention__________________________

"""squares={x:x*x for x in range(1,6)}
print(squares)

doubles={x:2*x for x in range(1,6)}
print(doubles)
"""


#.how to read multiple values from keyboard in a single line

"""a, b= [int(x) for x in input("enter 2 numbers :").split()]
print("priduct is :", a*b)"""


#._______replacing string with another string____________________


"""s1=s.replace("difficult","easy")
print(s1)
"""
# all concurences will be replaced

"""s="ababababababababababa"
s1=s.replace("a","b")
print(s1)"""
