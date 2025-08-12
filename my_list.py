# Step 1: Creating an empty list called my_list
my_list = []

# Step 2: Appending elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Step 3: Inserting value 15 at the second position (index 1)
my_list.insert(1, 15)

# Step 4: Extending with another list [50, 60, 70]
my_list.extend([50, 60, 70])

# Step 5: Removing the last element
my_list.pop()

# Step 6: Sorting in ascending order
my_list.sort()

# Step 7: Finding and printing the index of value 30
index_30 = my_list.index(30)
print("Final list:", my_list)
print("Index of value 30:", index_30)
