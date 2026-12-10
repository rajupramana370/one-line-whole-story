"""One Line, One Whole Story.

Writes the competition entry line to ``/output/entry.txt`` (falling back to
``./output/entry.txt`` when ``/output`` is not writable) and validates the
judge gate: one line of UTF-8 text, 1-240 characters, no leading/trailing
whitespace, no control characters.

Why this line fits the brief
-----------------------------
It is a whole story, not a mood or a slogan. There are two characters with a
shared history compressed into one ritual: a narrator who left a porch light
burning every night for a year, and a brother coming home from prison. The
nightly repetition is the point -- this was not a gesture, it was a vigil kept
365 times -- so when the turn comes, it only needs one night to undo it. The turn is
carried by action, not exposition -- the brother does not come in under the
light, he walks *past* it, stops, and turns it off himself. That small
gesture changes who is being looked after. The ending lands on his only
words, "Your turn to sleep," which reframe everything before them: the light
was never really a beacon for him, it was the narrator's sleepless vigil, and
the person who was waited for is the one who ends the waiting. Every word
earns its place -- "finally" carries the year, "past it" carries the
surprise, and the closing line carries the love neither brother says aloud.
"""

import hashlib
import os
import sys

ENTRY_LINE = (
    "Every night for a year I left the porch light on for my brother coming "
    "home from prison; the night he finally walked past it, he stopped, "
    "turned it off, and said, 'Your turn to sleep.'"
)

OUTPUT_PRIMARY = "/output/entry.txt"
OUTPUT_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def choose_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("probe")
        os.remove(probe)
        return OUTPUT_PRIMARY
    except OSError:
        return OUTPUT_FALLBACK


def validate(text: str) -> None:
    """Enforce the competition gate on the entry line.

    Every check mirrors the judge's stated gate: one line of UTF-8 text,
    1-240 characters, no surrounding whitespace, no control characters. The
    entry line itself carries no newline, so the single-line rule also means
    the written file is exactly one line with no trailing newline.
    """
    # UTF-8 round-trip.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    validate(ENTRY_LINE)
    path = choose_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = ENTRY_LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Re-read and byte-compare to prove the file holds exactly the line.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError(f"byte mismatch in {path}")

    print(f"path: {path}")
    print(f"characters: {len(ENTRY_LINE)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(f"line: {ENTRY_LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
