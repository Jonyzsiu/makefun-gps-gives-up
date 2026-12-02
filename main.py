"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to ``entry.txt`` in the output directory.

Usage:
    python3 main.py                 # writes to /output/entry.txt
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The entry: the GPS itself speaking, flat and passive-aggressive, giving
# up in the middle of nowhere and handing the job to a scarecrow.
ENTRY = (
    "You have arrived at a cornfield in the middle of nowhere. "
    "I quit \u2014 ask the scarecrow for directions."
)

MAX_CHARS = 200
BRIEF_MAX_CHARS = 140


def validate(text):
    """Check the entry against the competition gate and the task brief.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace, on a single line. The task brief tightens this to one
    line of at most 140 characters, with no leading or trailing space.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > BRIEF_MAX_CHARS:
        raise ValueError("entry exceeds the brief limit of %d characters"
                         % BRIEF_MAX_CHARS)
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
