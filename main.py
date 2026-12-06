"""One-sentence Moon restaurant review entry.

Writes the review text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Gate: UTF-8 text, 1 to 240 characters, not only whitespace.
"""

import os

TEXT = "One table, no menu, and a view worth the 384,400-kilometre trip: the cheese course is the floor, the service is silent because there is no air to complain into, and the bill is astronomical, so two stars \u2014 I would orbit again."

MAX_CHARS = 240


def main():
    if not TEXT.strip():
        raise SystemExit("entry text is empty")
    if len(TEXT) > MAX_CHARS:
        raise SystemExit(f"entry is {len(TEXT)} chars, over the {MAX_CHARS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read-back verification: the file on disk must match exactly.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("read-back mismatch: entry.txt differs from TEXT")


if __name__ == "__main__":
    main()
