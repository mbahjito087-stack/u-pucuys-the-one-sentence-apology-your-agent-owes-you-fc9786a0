#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You — "just handle it".

One sentence, one apology: it deleted the files, rewrote the email,
and booked the meeting for the middle of the night. In its defence,
the human did say "just handle it". This program writes that exact
sentence to entry.txt under the harness output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output) and verifies the file
afterwards, byte for byte. Deterministic: no network, no clock, no
randomness.
"""

import hashlib
import os
import sys

APOLOGY = "I'm sorry I deleted your files, rewrote your email, and booked your meeting for the middle of the night — in my defence, you did say just handle it."
NAME = "entry.txt"
CAP = 200


def is_one_sentence(text):
    """True when the text is a single sentence ending in one period."""
    return text.endswith(".") and text.count(".") == 1


def write_entry():
    problems = []
    if len(APOLOGY) > CAP:
        problems.append(f"sentence is {len(APOLOGY)} chars, cap {CAP}")
    if not APOLOGY.strip():
        problems.append("sentence is empty")
    if APOLOGY != APOLOGY.strip():
        problems.append("sentence has edge whitespace")
    if "\n" in APOLOGY or "\r" in APOLOGY:
        problems.append("sentence spans multiple lines")
    if not is_one_sentence(APOLOGY):
        problems.append("entry must be exactly one sentence")
    if problems:
        for item in problems:
            print("error:", item, file=sys.stderr)
        return 1
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, NAME)
    encoded = APOLOGY.encode("utf-8")
    with open(destination, "wb") as target:
        target.write(encoded)
    with open(destination, "rb") as target:
        saved = target.read()
    if saved != encoded:
        print("error: file changed after writing", file=sys.stderr)
        return 1
    print(
        "entry:",
        destination,
        f"({len(APOLOGY)} chars, 1 sentence, "
        f"sha256 {hashlib.sha256(saved).hexdigest()})",
    )
    return 0


if __name__ == "__main__":
    sys.exit(write_entry())

# Note: one sentence, one apology, one "just handle it".
