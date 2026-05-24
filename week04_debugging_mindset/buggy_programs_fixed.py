"""Fixed versions of buggy_programs.py."""


# Fix: input() returns str; convert to float before arithmetic.
def average_two_numbers():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return (a + b) / 2


# Fix: off-by-one. Iterate directly instead of indexing with `<=`.
def print_all_items():
    items = ["apple", "pear", "banana"]
    for item in items:
        print(item)


# Fix: `n % 2 == 1` tests odd. Use `== 0` for even.
def count_evens():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count = count + 1
    return count


if __name__ == "__main__":
    print("Average:", average_two_numbers())
    print_all_items()
    print("Evens:", count_evens())
