number_1 = 12
number_2 = 18

a = number_1
b = number_2

while b != 0:
    remainder = a % b
    a = b
    b = remainder

gcd = a
lcm = (number_1 * number_2) // gcd

print("LCM of", number_1, "and", number_2, "is", lcm)