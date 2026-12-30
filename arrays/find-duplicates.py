#  find all duplicate in list 

arr = [4, 3, 2, 7, 8, 2, 1, 5, 5]
duplicates = []

for num in arr:
    if arr.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print(duplicates)
