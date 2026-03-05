input_list = [1, 2, 3, 2, 4, 1, 2, 4, 5]

frequency = {}

for number in input_list:
    if number in frequency:
        frequency[number] = frequency[number] + 1
    else:
        frequency[number] = 1

print("Frequencies:", frequency)
    