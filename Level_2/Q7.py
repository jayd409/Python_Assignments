def find_median(numbers):
    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)

    if count % 2 != 0:
        middle_index = count // 2
        return sorted_numbers[middle_index]
    else:
        right_middle = count // 2
        left_middle = right_middle - 1
        median = (sorted_numbers[left_middle] + sorted_numbers[right_middle]) / 2
        return median

number_list = [7, 2, 5, 1, 9, 3]
result = find_median(number_list)
print("Median:", result)