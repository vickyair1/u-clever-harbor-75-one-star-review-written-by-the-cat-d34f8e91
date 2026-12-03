"""One-Star Review, Written by the Cat — entry program.

Writes the judged entry text to /output/entry.txt (UTF-8, no trailing
newline). The text is fixed, so every run produces identical bytes.
Gate: 1-130 characters, one non-empty ASCII line.
"""

import os
from pathlib import Path

# The cat's verdict on the home office: the headphones were bought
# for video calls, and the cat is the noise they cancel. One star,
# no appeal, closing line lands the joke.
ENTRY = (
    "One star. For his video calls he bought noise-cancelling "
    "headphones. I am the noise he cancelled."
)


def check_gate(text):
    """Refuse to write anything that would miss the sealed gate."""
    if not 1 <= len(text) <= 130:
        raise ValueError("entry length %d outside 1..130" % len(text))
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not text.isascii():
        raise ValueError("entry must be ASCII so bytes equal characters")


def main():
    check_gate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
