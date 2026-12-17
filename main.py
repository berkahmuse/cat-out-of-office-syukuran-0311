#!/usr/bin/env python3
"""Cat's Out-of-Office entry for @syukuran.

Angle: the confession. The owner is on vacation, so the cat finally
admits it has been answering his email for years -- every passive-
aggressive "per my last email" was the cat asleep on the keyboard.

The reply is assembled from its three beats (auto-reply header,
confession, punch) and checked against the gate before writing:
one line, 1-200 UTF-8 characters, not only whitespace. Output goes
to /output/entry.txt, or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is
set. The text is fixed, so every run is byte-identical.
"""

import hashlib
import os
import sys

BEATS = (
    "Auto-reply: he's on vacation, so a confession \u2014 "
    "I've been answering his emails for years.",
    "Every 'per my last email' was me asleep on the keyboard.",
)

LINE = " ".join(BEATS)


def gate(text):
    """Return the text if it passes the entry gate, else raise.

    Revision note: the confession only works if it reads like a real
    auto-reply, so the checks also refuse padding and double spaces --
    a sloppy confession would give the cat away for the wrong reason.
    """
    checks = [
        ("\n" not in text and "\r" not in text, "must be one line"),
        (1 <= len(text) <= 200, "must be 1-200 characters"),
        (bool(text.strip()), "must not be only whitespace"),
        (text == text.strip() and "  " not in text, "no padding"),
    ]
    for ok, why in checks:
        if not ok:
            raise ValueError("entry " + why)
    text.encode("utf-8")
    return text


def main():
    payload = (gate(LINE) + "\n").encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(payload)
    print(hashlib.sha256(payload).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
