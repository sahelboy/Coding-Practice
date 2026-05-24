"""TestEscape — week 4 mini-project. 3 rooms, one question each, 3 lives."""


def ask(question, correct_answer):
    """Return True if user's answer matches (case-insensitive, trimmed)."""
    given = input(question + " ").strip().lower()
    return given == correct_answer.strip().lower()


def play_room(room_number, question, answer, lives):
    print()
    print(f"--- Room {room_number} ---")
    while lives > 0:
        if ask(question, answer):
            print("Correct! The door unlocks.")
            return lives
        lives = lives - 1
        if lives > 0:
            print(f"Wrong. Lives left: {lives}")
        else:
            print("Wrong. You have no lives left.")
    return 0


def main():
    print("Welcome to TestEscape.")
    print("Answer one question per room to escape. You have 3 lives.")

    lives = 3

    lives = play_room(
        1,
        "What 7-letter word means 'a structure built to cross a river'?",
        "bridge",
        lives,
    )
    if lives == 0:
        print("Game over. You did not escape.")
        return

    lives = play_room(
        2,
        "How many sides does a hexagon have?",
        "6",
        lives,
    )
    if lives == 0:
        print("Game over. You did not escape.")
        return

    lives = play_room(
        3,
        "Which planet is known as the Red Planet?",
        "mars",
        lives,
    )
    if lives == 0:
        print("Game over. You did not escape.")
        return

    print()
    print(f"You escaped! Lives remaining: {lives}")


if __name__ == "__main__":
    main()
