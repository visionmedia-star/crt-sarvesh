# wap for change calculation
amt = int(input("enter amount to withdraw:"))
print("100 notes= ",(amt//100))
print("50 notes= ",(amt%100)//50)
print("20 notes= ",((amt%100)%50)//20)
print("10 notes= ",(((amt%100)%50)%20)//10)
print("5 notes= ",((((amt%100)%50)%20)%10)//5)
print("2 notes= ",(((((amt%100)%50)%20)%10)%5)//2)
print("1 notes= ",((((((amt%100)%50)%20)%10)%5)%2)//1)
