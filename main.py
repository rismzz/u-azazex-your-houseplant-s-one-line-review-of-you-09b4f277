#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — writes one line to /output/entry.txt.

Deterministic, no network, no randomness: the chosen line is embedded
below as a literal and written verbatim. One line, in the plant's own
voice: three stars for the faithful Sunday watering, docked for the
month-long vanishing act that follows — it survives on spite and pep
talks, and grudgingly allows it.
"""

from pathlib import Path

TEXT = (
    "Three stars: waters me every Sunday like clockwork, then forgets "
    "I exist for a month. I've learned to photosynthesize spite — but "
    "the pep talks help, so I'll allow it."
)


def main() -> None:
    # Gate: 1 to 199 Unicode code points, not only whitespace.
    # The line is 167 code points: comfortably inside the limit, one
    # sentence of praise, one of complaint, one grudging concession.
    assert 1 <= len(TEXT) <= 199, f"text is {len(TEXT)} code points"
    assert TEXT.strip(), "text must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
