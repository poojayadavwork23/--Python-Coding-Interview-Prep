array = [7, 12, 9, 11, 3]
for i in range(0, len(array)-1):
    for j in range(0, len(array)-i-1):
        if array[j] > array[j+1]:
            array[j], array[j+1] = array[j+1], array[j]
print(array)


'#reduce time to sort the array using "swapped=false and swapped=true " function'

array = [64, 34, 25, 12, 22, 11, 90, 5]
c = 0
for i in range(0, len(array)-1):
    swapped = False
    for j in range(0, len(array)-i-1):
        if array[j] > array[j+1]:
            array[j], array[j+1] = array[j+1], array[j]
            swapped = True
            c = c+1
    if not swapped:
        break
print(array)
print(c)

'# not we clearly visible by see using count function as "c" in the code'
array = [11, 5, 12, 22, 25, 34, 64, 90]
c = 0
for i in range(0, len(array)-1):
    swapped = False
    for j in range(0, len(array)-i-1):
        if array[j] > array[j+1]:
            array[j], array[j+1] = array[j+1], array[j]
            swapped = True
            c = c+1
    if not swapped:
        break
print(array)
print(c)