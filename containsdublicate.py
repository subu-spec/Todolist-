array = [2, 3, 6, 8, 6, 9, 5, 4, 3, 7, 8]
duplicate = [] # List to store duplicate elements
for i in range(len(array)): # Iterate through the array
    for j in range(i + 1, len(array)): # Iterate through the remaining elements
        if array[i] == array [j] and array [j] not in duplicate: # Check if the current element is a duplicate and not already in the duplicate list
            duplicate.append(array[j]) # Add the duplicate element to the list
            print(f"Duplicate found: {array[j]}") # Print the duplicate element