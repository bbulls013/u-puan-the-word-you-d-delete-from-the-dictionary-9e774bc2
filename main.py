"""Entry program for "The Word You'd Delete From the Dictionary".

Writes a single word to /output/entry.txt: the one word this entry
would erase from the dictionary forever.

The choice is Monday. Delete the word and the day goes with it:
no more Mondays, no more dreading the start of the week, and the
calendar simply skips from Sunday to Tuesday. The joke needs no
explanation, because everyone already knows exactly how Monday feels.

Deterministic: no randomness, no clock, no network, no input.
The same word is written on every run.
"""

import os

WORD = "Monday"
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Guard the gate before writing: exactly one word, 1-77 characters.
    assert 1 <= len(WORD) <= 77, "entry must be 1-77 characters"
    assert len(WORD.split()) == 1, "entry must be a single word"
    assert WORD.strip() == WORD, "entry must have no surrounding whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
