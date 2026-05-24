"""CLI to-do list. Backed by a list[str]: ordered, indexable, duplicates allowed."""


def show(tasks):
    if not tasks:
        print("(no tasks)")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def add(tasks, text):
    text = text.strip()
    if text == "":
        print("Cannot add an empty task.")
        return
    tasks.append(text)


def delete(tasks, raw_number):
    try:
        number = int(raw_number)
    except ValueError:
        print("That is not a number.")
        return
    if number < 1 or number > len(tasks):
        print("There is no task with that number.")
        return
    removed = tasks.pop(number - 1)
    print(f"Removed: {removed}")


def main():
    tasks = []
    print("To-Do List. Commands: add <text> | del <number> | show | quit")
    while True:
        line = input("> ").strip()
        if line == "":
            continue
        if line == "quit":
            break
        if line == "show":
            show(tasks)
            continue
        if line.startswith("add "):
            add(tasks, line[len("add "):])
            continue
        if line.startswith("del "):
            delete(tasks, line[len("del "):])
            continue
        print("Unknown command. Use: add <text> | del <number> | show | quit")


if __name__ == "__main__":
    main()
