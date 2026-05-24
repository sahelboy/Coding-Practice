def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        print("Error: cannot divide by zero")
        return None
    return a / b


print("Simple Calculator")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("1 - Add")
print("2 - Subtract")
print("3 - Multiply")
print("4 - Divide")

choice = input("Choose an operation: ")

if choice == "1":
    result = add(num1, num2)

elif choice == "2":
    result = subtract(num1, num2)

elif choice == "3":
    result = multiply(num1, num2)

elif choice == "4":
    result = divide(num1, num2)

else:
    result = None
    print("Invalid choice")

if result != None:
    print("Result:", result)
