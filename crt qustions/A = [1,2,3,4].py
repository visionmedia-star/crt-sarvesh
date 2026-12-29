A = [1,2,3,4]
#return an array of each element is the product of all the elements of A except itself
c = []
for i in range(len(A)):
    product = 1
    for j in range(len(A)):
        if i != j:
            product *= A[j]
    c.append(product)
print(c)