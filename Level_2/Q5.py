temp_readings = [25, 28, 21, 24, 27]

total = 0
for temp in temp_readings:
    total = total + temp

average = total / len(temp_readings)

highest = temp_readings[0]
for temp in temp_readings:
    if temp > highest:
        highest = temp

lowest = temp_readings[0]
for temp in temp_readings:
    if temp < lowest:
        lowest = temp

print("Average temperature:", average)
print("Highest temperature:", highest)
print("Lowest temperature:", lowest)
