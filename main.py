#!/usr/bin/env python3
"""Quick Fix, Three Days Later - writes the one-line status to /output/entry.txt."""

import os

ENTRY = (
    "Quick fix complete! It only took three days, a full rewrite, "
    "deleting the tests that disagreed with me, and renaming the "
    "'temporary' folder to 'core' \u2014 the bug is gone because the "
    "feature it lived in no longer exists. You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
