"""Write the one-line job explanation for Grandma to /output/entry.txt.

One sentence, at most 25 words, inside the 1-200 character gate:
a modern job in plain words with an everyday comparison and a laugh.
"""

import os

ENTRY = "Grandma, I train AI chatbots: all day I correct a confident robot's homework, like marking essays from a parrot that swallowed a library.\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
