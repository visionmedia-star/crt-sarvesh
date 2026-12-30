"""for i in range(1, 4):
    for j in range(1, 4):
        print(i, end=" ")
    print()"""

             
             # nested loop

"""n=int(input("entar the no of rows: "))
for i in range(1, n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()"""

#ascii code

"""n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(chr(64+i),end=" ")
    print()
"""

"""n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(n+i-i,end=" ")
    print()
"""

"""n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(1,1+i):
        print("*",end=" ")
    print()"""


"""n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(1,1+i):
        print(chr(64+i),end=" ")
    print()"""



"""n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    for j in range(1,n+2-i):
        print(chr(65+n-i),end=" ")
    print()"""


n=int(input("enter the no of rows: "))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        print(i,end=" ")
    print()