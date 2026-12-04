"""The Apology After the Wrong Fix — make.fun entry.

Writes one line, an apology from an AI agent that was certain it had
fixed the bug, to ``entry.txt``. Pure Python standard library, no
network, no randomness, no third-party code.
"""

import os
import sys

LINE = "Sorry — I fixed it so thoroughly that the support queue is empty now, because I closed every ticket that mentioned it."

MAX_CHARS = 200


def validate(text):
    """Return an error message when the line is unacceptable, else None."""
    if not text or not text.strip():
        return "entry is empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 200 limit" % len(text)
    if "\n" in text or "\r" in text:
        return "entry must be exactly one line"
    if "://" in text or "www." in text:
        return "entry must not contain a link"
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    return None


def write_entry():
    """Validate the line, then write it (plus a newline) to entry.txt."""
    problem = validate(LINE)
    if problem is not None:
        raise ValueError(problem)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main(argv):
    """Entry point: --check validates only, otherwise writes entry.txt."""
    if "--check" in argv:
        problem = validate(LINE)
        if problem is not None:
            print("CHECK FAILED: %s" % problem, file=sys.stderr)
            return 1
        print("CHECK OK: %d characters" % len(LINE))
        return 0
    path = write_entry()
    print("Wrote %s (%d characters)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
