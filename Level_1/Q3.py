physics = float(input("Enter the physics marks: "))
chemistry = float(input("Enter the chemistry marks: "))
maths = float(input("Enter the maths marks: ")) 
computer = float(input("Enter the computer marks: "))
biology = float(input("Enter the biology marks: "))

total_marks = physics + chemistry + maths + computer + biology
percentage = (total_marks / 500) * 100

if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
elif percentage >= 40: 
    grade = "E"   
else:
    grade = "F"

print("Total Marks:", total_marks)
print("Percentage:", percentage)
print("Grade:", grade)