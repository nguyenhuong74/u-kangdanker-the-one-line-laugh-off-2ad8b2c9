"""The One-Line Laugh-Off entry.

Writes a single original one-liner to /output/entry.txt.
"""

import os

LINE = "I told my dentist I floss daily; my gums immediately asked for a lawyer."
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return True when text passes the bounty gate.

    The gate wants UTF-8 text of 1 to 200 characters that is not only
    whitespace; this entry additionally holds itself to a single line
    with no stray surrounding space, so the judge reads exactly one line.
    """
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 200:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if text != text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate(LINE):
        raise ValueError("entry line failed validation")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
