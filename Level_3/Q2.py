with open("demo.txt", "w") as file:
    file.write("This is line one\n")
    file.write("This is line two\n")
    file.write("This is line three\n")
    file.write("This is line four\n")

with open("demo.txt", "r") as file:
    lines = file.readlines()

line_count = len(lines)
print("Number of lines in the file:", line_count)