string_1 = "listen"
string_2 = "silent"

sorted_string_1 = sorted(string_1.lower())
sorted_string_2 = sorted(string_2.lower())

if sorted_string_1 == sorted_string_2:
    print(string_1, "and", string_2, "are anagrams.")
else:
    print(string_1, "and", string_2, "are not anagrams.")
