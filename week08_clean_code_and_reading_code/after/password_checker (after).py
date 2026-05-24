"""Password checker — refactor of week 2."""

CORRECT_PASSWORD = "sahel123"
MAX_ATTEMPTS = 3


def check_password():
    """Return True on success, False after MAX_ATTEMPTS failures."""
    for attempt_number in range(1, MAX_ATTEMPTS + 1):
        entered = input("Enter the password: ")
        if entered == CORRECT_PASSWORD:
            return True
        remaining = MAX_ATTEMPTS - attempt_number
        if remaining > 0:
            print(f"Wrong password. {remaining} attempt(s) left.")
    return False


def main():
    print("Password Checker")
    if check_password():
        print("Access granted")
    else:
        print("Too many attempts")


if __name__ == "__main__":
    main()
