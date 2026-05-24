def make_uppercase(text):
    return text.upper()


def make_lowercase(text):
    return text.lower()


def count_characters(text):
    return len(text)


print("Text Formatter")

user_text = input("Enter some text: ")

print("1 - Make uppercase")
print("2 - Make lowercase")
print("3 - Count characters")

choice = input("Choose an option: ")

if choice == "1":
    result = make_uppercase(user_text)
    print(result)

elif choice == "2":
    result = make_lowercase(user_text)
    print(result)

elif choice == "3":
    result = count_characters(user_text)
    print("Number of characters:", result)

else:
    print("Invalid option")
