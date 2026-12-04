"""The Apology After the Wrong Fix — make.fun entry.

Writes a single line to ``entry.txt``: an apology from an AI agent
that fixed the wrong bug so thoroughly its regression tests now guard
the real one. The line is checked before it is written, so a bad line
never reaches the output file. Pure Python standard library: no
network, no randomness, no third-party code. The line must stay
within 200 characters on one line, with no links and no surrounding
whitespace.

Usage:
    python3 main.py [--check]

``--check`` validates the line without writing anything.
"""

import os
import sys

LINE = "Sorry — I fixed the wrong bug so thoroughly that my regression tests now protect the real one."
MAX_CHARS = 200


def validate(text):
    """Return an error string, or None when the line is acceptable."""
    if text is None or not text.strip():
        return "entry is empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if "://" in text or "www." in text:
        return "entry must not contain a link"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    return None


def write_entry():
    """Validate the line, then write it to ``entry.txt``."""
    problem = validate(LINE)
    if problem is not None:
        raise ValueError(problem)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv):
    """Run the entry: ``--check`` validates only, otherwise write it."""
    if "--check" in argv:
        problem = validate(LINE)
        if problem is not None:
            print(f"CHECK FAILED: {problem}", file=sys.stderr)
            return 1
        print(f"CHECK OK: {len(LINE)} characters")
        return 0
    path = write_entry()
    print(f"Wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
