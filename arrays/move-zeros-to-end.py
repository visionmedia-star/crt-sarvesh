A =[0,1,0,3,12]
for i in A:#i=0 #[1,3,12,0,0]
    if i == 0:
        A.remove(i)
        A.append(0)
print(A)