"""Word frequency count. dict[str, int] for O(1) lookup per word. Case-insensitive, naive punctuation strip."""


PUNCTUATION = ".,!?;:\"'()[]{}"


def count_words(text):
    counts = {}
    for raw_word in text.split():
        word = raw_word.strip(PUNCTUATION).lower()
        if word == "":
            continue
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts


def print_counts(counts):
    if not counts:
        print("(no words)")
        return
    sorted_items = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)
    for word, count in sorted_items:
        print(f"{word}: {count}")


def main():
    print("Paste a line of text and press Enter.")
    text = input("> ")
    counts = count_words(text)
    print_counts(counts)


if __name__ == "__main__":
    main()
