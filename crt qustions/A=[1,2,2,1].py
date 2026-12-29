A=[1,2,2,1]
B=[2,2]
c=[]
for i in B:
    if i in A and i not in c:
        c.append(i)
print(c)
#time complexity 0(1)+0(n)=0(n)