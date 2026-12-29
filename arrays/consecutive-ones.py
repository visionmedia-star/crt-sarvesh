A = [1,1,0,1,1,1,0,1,1,1,1,]
# find consecutive 1's in the list
consecutive_1s = []
count = 0
for i in A:
    if i == 1:
        count += 1
    else:
        if count > 0:
            consecutive_1s.append(count)
        count = 0
if count > 0:
    consecutive_1s.append(count)
print(consecutive_1s)