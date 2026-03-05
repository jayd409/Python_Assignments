arr = [1, 2, 3, 4, 5]
D = 2

last_part = arr[-D:]
first_part = arr[:-D]
rotated = last_part + first_part

print("Original array:", arr)
print("After rotation:", rotated)