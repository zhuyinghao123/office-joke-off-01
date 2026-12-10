"""The One-Sentence Office Joke-Off: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

SENTENCE = "After 212 slides of 'quick sync', the intern asked when the meeting ends, and the manager said, 'It doesn't — it just becomes next week's meeting.'"

MAX_CHARS = 200
ENTRY_FILENAME = "entry.txt"


def validate(sentence: str) -> None:
    """One sentence, under 200 characters, no internal line breaks."""
    if len(sentence) >= MAX_CHARS:
        raise ValueError(f"entry is {len(sentence)} chars, limit is under {MAX_CHARS}")
    if "\n" in sentence or sentence.count(".") + sentence.count("!") + sentence.count("?") != 1:
        raise ValueError("entry must be a single sentence")


def write_entry(sentence: str, out_dir: str) -> str:
    """Write the entry text and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(sentence)
    return path


def main() -> None:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(SENTENCE, out_dir)
    print(SENTENCE)


if __name__ == "__main__":
    main()
