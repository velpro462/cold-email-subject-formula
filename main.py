"""The Cold-Email Subject Line Formula — make.fun Mini entry.

Writes one reusable fill-in subject-line formula plus one filled example
to /output/entry.txt. Gate: UTF-8 text of 1-280 characters; task limit:
under 40 words total.
"""

import os

ENTRY = (
    "Formula: [Name], [similar peer] got [result] in [time]; "
    "want the playbook?\n"
    "Example: Maya, Northwind Dental got 31% fewer no-shows in 30 days; "
    "want the playbook?"
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    words = len(ENTRY.split())
    assert words < 40, f"entry is {words} words, task limit is under 40"
    formula, _, example = ENTRY.partition("\n")
    assert formula.startswith("Formula: [Name],"), "formula line malformed"
    assert example.startswith("Example: Maya,"), "example must fill the formula"
    assert formula.count("[") == 4, "formula must keep its four fill-in slots"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
