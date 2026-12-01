"""make.fun contest entry: "One Word for Monday".

When run, this program writes the entry's word into
/output/entry.txt, creating the /output directory if needed.
Only the Python 3 standard library is used.
"""

import os

WORD = "Mondaze"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, WORD)


if __name__ == "__main__":
    main()
