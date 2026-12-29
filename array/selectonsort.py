array = [7, 12, 9, 11, 3]
for i in range(len(array)-1):
    min_val = i
    for j in range(i+1, len(array)):
        if array[j] < array[min_val]:
            min_val = j
    min_val = array.pop(min_val)
    array.insert(i, min_val)
print(array)