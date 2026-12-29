array = [7, 12, 9, 4, 11]
min_val = array[0]
for i in range(0, len(array)):
    if array[i] < min_val:
        min_val = array[i]
print("lowest value is ", min_val)


