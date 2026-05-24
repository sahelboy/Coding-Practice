"""Calculator — refactor of week 3."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}


def ask_float(prompt):
    return float(input(prompt))


def ask_operation():
    for key, (label, _func) in OPERATIONS.items():
        print(f"{key} - {label}")
    return input("Choose an operation: ")


def main():
    print("Simple Calculator")
    a = ask_float("Enter the first number: ")
    b = ask_float("Enter the second number: ")
    choice = ask_operation()

    if choice not in OPERATIONS:
        print("Invalid choice")
        return

    _label, func = OPERATIONS[choice]
    try:
        print("Result:", func(a, b))
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
