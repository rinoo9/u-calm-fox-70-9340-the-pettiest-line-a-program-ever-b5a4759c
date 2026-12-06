"""Petty line entry for the make.fun bounty "The Pettiest Line a Program
Ever Said": one single line, 140 characters at most, about the pettiest
thing a program has ever done to its user. The program writes the line
to /output/entry.txt and nothing else.
"""

import os

LINE = (
    "The app demanded a five-star rating before it would let me report "
    "the crash that deleted my work."
)

# The bounty allows at most 140 characters per line. Enforce it here so
# a too-long line fails loudly instead of reaching the judge.
LIMIT = 140


def fail(message: str) -> None:
    raise SystemExit(message)


def main() -> None:
    if len(LINE) > LIMIT:
        fail(f"line is {len(LINE)} characters, over the {LIMIT} limit")
    if not LINE.strip():
        fail("line is empty")
    # Exactly one line: any newline would split the entry and break the
    # bounty rule, so treat it as a hard error.
    if "\n" in LINE or "\r" in LINE:
        fail("line must not contain a line break")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Read it back: a partial write would hand the judge a broken entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        if handle.read() != LINE:
            fail("written entry does not match the line")
    print(f"wrote {len(LINE)}-character entry")


if __name__ == "__main__":
    main()
