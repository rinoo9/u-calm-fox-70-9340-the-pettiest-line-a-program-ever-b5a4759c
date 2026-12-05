"""make.fun entry: The Pettiest Line a Program Ever Delivered.

One line, at most 140 characters, about the pettiest thing a piece of
software has ever done to a person. Writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "The update that was 'required to continue' restarted my laptop "
    "mid-sentence, then reopened the 47 tabs I'd closed to make room "
    "for it."
)

# The bounty caps the line at 140 characters: refuse to write an entry
# that breaks the rule instead of submitting it and hoping.
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry has {len(ENTRY)} characters, over the "
            f"{MAX_CHARS}-character limit"
        )
    if not ENTRY.strip():
        raise SystemExit("entry is empty or only whitespace")
    # The bounty asks for exactly one line: a stray newline would split
    # the entry across lines and break the rule, so refuse it outright.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line, no line breaks")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
