A = [1,2,3,4,5]
B = []
#rotate the array to the right by given no of steps
for i in A:
    for j in range (i):
        B.append(i)
print(B)