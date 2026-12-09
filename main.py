"""The Funniest Lazy One-Liner — make.fun entry.

Writes exactly one joke about being lazy (max 200 characters)
to /output/entry.txt.
"""

import os

ENTRY = "I put 'exercise' on my to-do list just so I could enjoy crossing it off by napping."

MAX_CHARS = 200


def validate(entry: str) -> None:
    """The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, and a single line about being lazy."""
    assert entry, "entry must not be empty"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, over the {MAX_CHARS} cap"
    assert "lazy" in entry.lower() or "nap" in entry.lower(), "entry must be about being lazy"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-char one-liner to /output/entry.txt")


if __name__ == "__main__":
    main()
