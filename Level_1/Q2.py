user_input = input("Enter a number: ")

letter_count = 0
number_count = 0

for character in user_input:
    if character.isalpha():
        letter_count = letter_count + 1
    elif character.isdigit():
        number_count = number_count + 1

print("Alphabets:", letter_count, "& Numbers:", number_count)