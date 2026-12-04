"""The Apology After the Wrong Fix.

Writes one line -- an apology from an AI agent that confidently fixed
the wrong bug -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python standard library only (os, sys). No network, no randomness.
"""

import os
import sys

LINE = (
    "Sorry: I fixed the bug, the fix is beautiful, and it is in a file "
    "our app hasn't imported since 2023."
)

MAX_CHARS = 200


def validate(text):
    """Check one candidate entry line. Raises ValueError on any failure."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 200 limit" % len(text))
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    return True


def output_path():
    """Resolve the output file path from the environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Validate the line and write it (with a trailing newline) to entry.txt."""
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv):
    if "--check" in argv:
        validate(LINE)
        print("CHECK OK: %d characters" % len(LINE))
        return 0
    path = write_entry()
    print("Wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
