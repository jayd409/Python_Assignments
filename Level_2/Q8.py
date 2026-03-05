def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for character in text:
        if character in vowels:
            count = count + 1
    return count

my_string = "Hello, World!"
result = count_vowels(my_string)
print("Number of vowels:", result)