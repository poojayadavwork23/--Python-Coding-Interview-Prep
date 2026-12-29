array = [7, 12, 9, 11, 3]
for i in range(0, len(array)-1):
    for j in range(0, len(array)-i-1):
        if array[j] > array[j+1]:
            array[j], array[j+1] = array[j+1], array[j]
print(array)
