# find the maximum and minimum element 

def find_max_min(arr):
    maximum = arr[0]
    minimum = arr[0]

    for num in arr:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    return maximum, minimum


arr = [5, 3, 9, 2, 8]
maximum, minimum = find_max_min(arr)

print("Maximum:", maximum)
print("Minimum:", minimum)

# sorting 

"""mylist = [7, 3, 9, 2, 8]
mylist.sort()
print(mylist)
print(mylist[-3])"""


# remove a duplicate from unsorted array 

"""array = [3,2,3,1,2,4]
result = []

for num in array:
    if num not in result:
        result.append(num)

print(result)"""



# count negative and positive numbers in a list:

"""sample = [3,-2, 7, -1, 0, 5, -4]
negative = []
positive = []

for num in sample:
    if num < 0:
        negative.append(num)
    elif num > 0:
        positive.append(num)

print(positive)
print(negative)"""