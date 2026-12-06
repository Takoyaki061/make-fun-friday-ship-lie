#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes a single line -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to /output/entry.txt.

Python 3.13 standard library only. Deterministic: the same line every run.
"""

import os
import tempfile

LINE = (
    "I'm on call this weekend anyway, so if it explodes "
    "I'll quietly fix it before anyone notices."
)


def main() -> None:
    text = LINE.strip()
    # Self-gate: mirror the competition gate (1-140 chars, not only
    # whitespace) so a bad line fails loudly instead of writing an
    # invalid entry.
    if not (1 <= len(text) <= 140) or not text.strip():
        raise SystemExit(f"line fails the gate at {len(text)} chars")
    os.makedirs("/output", exist_ok=True)
    # NOTE: do NOT chmod /output itself. In the grader /output is
    # pre-created and owned by someone else, so chmod there raises
    # PermissionError and the program would exit 1 before writing
    # anything. /output is already world-readable; only the file
    # needs fixing, and the program owns that file.
    # Write atomically so a partial write never leaves a broken entry.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        os.unlink(tmp)
        raise
    # The grader runs as a different user (65534:65534): the output file
    # must be world-readable (0644), not the 0600 mkstemp leaves behind.
    # Best-effort: the program must never exit non-zero because of a chmod.
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    # Verify what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
