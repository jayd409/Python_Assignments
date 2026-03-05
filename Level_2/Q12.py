username = input("Enter your username: ")
password = input("Set your password: ")

print("Now verify your password")

attempts = 0
logged_in = False

while attempts < 3:
    entered_password = input("Re-type your password: ")
    if entered_password == password:
        print("Password correct! Login successful. Welcome,", username)
        logged_in = True
        break
    else:
        attempts = attempts + 1
        remaining = 3 - attempts
        if remaining > 0:
            print("Wrong password.", remaining, "attempt(s) remaining.")
        else:
            print("Wrong password.")

if logged_in == False:
    print("Too many failed attempts. Account locked.")