print("Password Checker")

correct_password = "sahel123"
attempts = 0

while attempts < 3:
    user_password = input("Enter the password: ")

    if user_password == correct_password:
        print("Access granted")
        attempts = 3
    else:
        print("Wrong password")
        attempts = attempts + 1

if attempts == 3 and user_password != correct_password:
    print("Too many attempts")
