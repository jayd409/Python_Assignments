my_list = [10, 20, 30, 40, 50]

print("The list is:", my_list)
print("Valid indexes are 0 to", len(my_list) - 1)

index = int(input("Enter an index to access: "))

try:
    value = my_list[index]
    print("Value at index", index, "is:", value)
except IndexError:
    print("Error! Index", index, "does not exist in the list")
    print("The list only has", len(my_list), "items")