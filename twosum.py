array1 = [4, 3, 6, 5]
array2 = [6,8, 2, 4]
# for  x, y in zip(array1, array2): # Iterate through both arrays simultaneously
#     if x + y == 8: # Check if the sum of the current elements equals 8
#         print(x, y) 
for i in range(len(array1)): # Iterate through the first array
    for j in range(len(array2)): # Iterate through the second array
        if array1[i] + array2[j] == 8: # Check if the sum of the current elements equals 8
            print(array1[i], array2[j]) # Print the pair of elements that sum to 8