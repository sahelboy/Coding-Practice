"""Three small programs, each with one deliberate bug. Fixes in buggy_programs_fixed.py."""


# Bug 1: TypeError when dividing. Should return the average.
def average_two_numbers_buggy():
    a = input("Enter first number: ")
    b = input("Enter second number: ")
    return (a + b) / 2


# Bug 2: IndexError. Should print every item.
def print_all_items_buggy():
    items = ["apple", "pear", "banana"]
    i = 0
    while i <= len(items):
        print(items[i])
        i = i + 1


# Bug 3: wrong result, no error. Should count even numbers.
def count_evens_buggy():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]
    count = 0
    for n in numbers:
        if n % 2 == 1:
            count = count + 1
    return count


if __name__ == "__main__":
    print("Bug 1 — average_two_numbers_buggy():")
    print(average_two_numbers_buggy())

    print("Bug 2 — print_all_items_buggy():")
    print_all_items_buggy()

    print("Bug 3 — count_evens_buggy():")
    print("Got:", count_evens_buggy(), "(expected 4)")
