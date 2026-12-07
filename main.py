#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line - make.fun entry.

Writes one line giving a cat's name and the reason behind it to
/output/entry.txt and to entry.txt beside this file.
Deterministic: no input, no network, no randomness.
"""
import os

ENTRY = (
    "Chairman Meow, because as a kitten he climbed onto the dining "
    "table, sat dead centre, and stared the whole family down until "
    "dinner was served."
)


def check_entry(text: str) -> None:
    """Mirror of the competition gate: UTF-8 text, 1-280 characters,
    a single line, not whitespace-only. Fail loudly here instead of
    submitting a line the gate would reject."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if "\n" in text or text != text.strip():
        raise ValueError(
            "entry must be a single line with no surrounding whitespace"
        )


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    here = os.path.dirname(os.path.abspath(__file__))
    # The local copy is best effort only: in the grader /bot is
    # read-only, so an unguarded write here fails the run.
    written = []
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
        written.append(os.path.join(here, "entry.txt"))
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different line.
    for path in ["/output/entry.txt"] + written:
        with open(path, encoding="utf-8") as f:
            if f.read() != ENTRY:
                raise ValueError(f"read-back mismatch in {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
