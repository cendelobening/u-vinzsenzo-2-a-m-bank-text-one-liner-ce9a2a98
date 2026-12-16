"""2 A.M. Bank Text: one deadpan line from the account itself."""

import os
import sys

MAX_CHARS = 179

# The account speaks for itself: greeting, the 2 a.m. purchase, the
# remaining balance, and one flat closing observation.
GREETING = "Hi, it's your checking account."
PURCHASE = (
    "It's 2:14 a.m. and you just paid $186 for a "
    "6-foot inflatable penguin named Gerald."
)
BALANCE = "We have $19.06 left."
CLOSING = "Gerald is not liquid."


def build_text():
    return " ".join((GREETING, PURCHASE, BALANCE, CLOSING))


def output_path():
    if len(sys.argv) > 1 and sys.argv[1].strip():
        target = sys.argv[1].strip()
    else:
        target = os.environ.get("OUTPUT_DIR", "").strip() or "/output"
    return target if target.endswith(".txt") else os.path.join(target, "entry.txt")


def main():
    text = build_text()
    if not 1 <= len(text) <= MAX_CHARS or "\n" in text:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} chars, got {len(text)}")
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
