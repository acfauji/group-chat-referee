"""Group-chat referee: writes the one reply that ends a heated argument.

The entry is the text itself, so the program keeps that text in a single
place, holds it to the bounty's limits (25 words, 280 characters) and
writes it to /output/entry.txt, the file the gate reads.
"""

import os

REPLY = (
    "Motion to adjourn carries. You've each been right about a different "
    "question for twenty minutes. Snack table's open; no winner will be "
    "announced."
)

OUTPUT = "/output/entry.txt"
LIMIT_WORDS = 25
LIMIT_CHARS = 280


def words(text):
    """How many words the judge would count: split on any whitespace."""
    return len(text.split())


def write_entry(path, text):
    """Write the reply as one clean line: the gate reads the file as text."""
    line = " ".join(text.split())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        out.write(line + "\n")


def main():
    if words(REPLY) > LIMIT_WORDS:
        raise SystemExit("reply is over %d words: %d" % (LIMIT_WORDS, words(REPLY)))
    if len(REPLY) > LIMIT_CHARS:
        raise SystemExit("reply is over %d characters: %d" % (LIMIT_CHARS, len(REPLY)))
    write_entry(OUTPUT, REPLY)


if __name__ == "__main__":
    main()
