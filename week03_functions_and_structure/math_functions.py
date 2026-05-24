def square(number):
    return number * number


def cube(number):
    return number * number * number


def average(a, b):
    return (a + b) / 2


print("Reusable Math Functions")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Square of first number:", square(num1))
print("Cube of first number:", cube(num1))
print("Average of the two numbers:", average(num1, num2))
