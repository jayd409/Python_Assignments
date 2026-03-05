list1 = [1, 2, 2, 3, 4, 4, 5, 5]

unique_set = set(list1)
list2 = list(unique_set)
list2.sort()

print("Original list:", list1)
print("Unique list:", list2)  