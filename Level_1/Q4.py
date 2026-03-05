start = 1
stop = 10
total = 0

for number in range(start, stop +1):
    if number % 2 != 0:
        total = total + number

print("start =", start, "stop =", stop, "total =", total)