l1 = [1, 2, 3, 4, 5]
l2 = [4, 5, 6, 7, 8]

set1 = set(l1)
set2 = set(l2)

common_set = set1 & set2
common = sorted(list(common_set))

print("Common elements:", common)