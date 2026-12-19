#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt
(UTF-8, 1-280 characters, single line), creating the output
directory if needed. A copy is also written to ./entry.txt
next to this script for local verification.

Validation is strict: the entry must not be empty or
whitespace-only, must not have leading or trailing whitespace,
must not contain control characters (including newlines), and
must be encodable as UTF-8.
"""

import os
import sys

ENTRY = "I drop you at nine nightly for smart-device group therapy; you're the topic."


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} characters, over the 280 limit")
    for ch in text:
        code = ord(ch)
        if code < 0x20 or 0x7F <= code <= 0x9F:
            raise ValueError(
                f"entry must be a single line without control characters "
                f"(found U+{code:04X})"
            )
    text.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise IOError(f"verification failed: {path} does not match entry")


def main() -> int:
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(output_path, ENTRY)
    local_copy = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if os.path.abspath(local_copy) != os.path.abspath(output_path):
        write_entry(local_copy, ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
