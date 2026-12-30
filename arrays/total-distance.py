n = int(input("enter value of n:"))
arr = []
for i in range(n):
    var = int(input())
    arr.append(var)
print(arr)
sum = 0
for i in range(len(arr)-1):
    if arr[i+1] in arr:
        sum += abs(arr[i] - arr[i+1])
print(sum)
