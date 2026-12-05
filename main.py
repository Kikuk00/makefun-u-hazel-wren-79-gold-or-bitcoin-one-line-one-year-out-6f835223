"""Gold or Bitcoin: One Line, One Year Out.

Writes a single fixed line of plain text to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (fallback: /output).

The line picks gold as the better store of value a year from today and
gives a concrete reason: gold's purchasing power holds steady while
Bitcoin has just demonstrated the opposite, falling sharply in the very
week of this entry.

Deterministic, no network, no randomness, no file reads outside this
program. Python 3.13, standard library only.
"""

import os

LINE = (
    "Gold \u2014 a year from now it still buys the same loaf while "
    "Bitcoin is still apologizing for the week it lost half its value."
)


def validate(text: str) -> None:
    """Check that text satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one line: the only newline allowed is a single trailing one.
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line with one trailing newline")
    body = text[:-1]
    if body != body.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 and ch != "\n" for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises UnicodeEncodeError on invalid content


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = LINE + "\n"
    validate(text)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # Re-read the written file and re-validate it, so what is on disk is
    # exactly what was checked — a write that silently corrupted the text
    # (wrong encoding, partial flush) must fail here, not at grading.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    validate(written)
    assert written == text


if __name__ == "__main__":
    main()
