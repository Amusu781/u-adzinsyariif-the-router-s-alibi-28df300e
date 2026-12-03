#!/usr/bin/env python3
"""The Router's Alibi — writes the router's one-line excuse to /output/entry.txt.

The program is deterministic: every run writes the exact same bytes.
"""

import os
import shutil

# The router's excuse, spoken in the first person, punch landing last.
LINE = "I didn't drop you mid-interview — I was buffering, and your answer needed the dramatic pause more than you did."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Create the output directory first, before any file write.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself:
    # the grader runs as a non-root user (uid 65534) and deleting the
    # directory itself would fail with EACCES, so only its entries go.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Guard: the gate requires 1-140 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-whitespace characters")
    # Write the single line with no trailing newline.
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
