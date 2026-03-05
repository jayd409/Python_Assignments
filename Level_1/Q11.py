num = 987

print("Starting number:", num)

while num >= 10:
    digit_sum = 0
    for digit_character in str(num):
        digit_sum = digit_sum + int(digit_character)
    print("Sum of digits of", num, "=", digit_sum)
    num = digit_sum

print("Final single digit:", num)