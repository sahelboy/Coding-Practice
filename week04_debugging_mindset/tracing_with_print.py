"""Using print() to trace execution. Find-largest, written twice: traced and clean."""


def find_largest_traced(numbers):
    print("--- start ---")
    print("input:", numbers)

    largest = numbers[0]
    print("initial guess for largest:", largest)

    for i in range(1, len(numbers)):
        current = numbers[i]
        print(f"step {i}: comparing current={current} against largest={largest}")
        if current > largest:
            largest = current
            print(f"  -> new largest: {largest}")
        else:
            print("  -> no change")

    print("--- end ---")
    return largest


def find_largest(numbers):
    largest = numbers[0]
    for i in range(1, len(numbers)):
        if numbers[i] > largest:
            largest = numbers[i]
    return largest


if __name__ == "__main__":
    sample = [3, 7, 2, 9, 4, 1]
    print("Traced run:")
    result = find_largest_traced(sample)
    print("result:", result)

    print()
    print("Clean run:", find_largest(sample))
