"""Student grade manager. dict[name, list[grade]] — dict for lookup, list for repeatable/ordered grades."""


def add_grade(grades, name, value):
    if name not in grades:
        grades[name] = []
    grades[name].append(value)


def average(values):
    if not values:
        return 0.0
    return sum(values) / len(values)


def show_report(grades):
    if not grades:
        print("(no students)")
        return
    for name in sorted(grades.keys()):
        student_grades = grades[name]
        print(f"{name}: grades={student_grades} average={average(student_grades):.2f}")


def main():
    grades = {}
    print("Student Grades. Commands: add <name> <grade> | report | quit")
    while True:
        line = input("> ").strip()
        if line == "":
            continue
        if line == "quit":
            break
        if line == "report":
            show_report(grades)
            continue
        if line.startswith("add "):
            parts = line.split()
            if len(parts) != 3:
                print("Usage: add <name> <grade>")
                continue
            name = parts[1]
            try:
                value = float(parts[2])
            except ValueError:
                print("Grade must be a number.")
                continue
            add_grade(grades, name, value)
            continue
        print("Unknown command. Use: add <name> <grade> | report | quit")


if __name__ == "__main__":
    main()
