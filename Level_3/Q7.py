students = ["Sam", "Alice", "Mona"]
subjects = ["Commerce", "Science", "Computer"]

result = {}
for i in range(len(students)):
    student = students[i]
    subject = subjects[i]
    result[student] = subject

print("Result:", result)