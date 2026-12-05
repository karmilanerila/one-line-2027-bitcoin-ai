#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to entry.txt. Deterministic: the same line on every run, no input, no
network, no clock, no randomness.
"""

import os
import stat

# The entry: one line, at most 180 characters, naming Bitcoin, AI and 2027,
# with a falsifiable price threshold and a concrete mechanism.
LINE = (
    "Bitcoin tops $250,000 in 2027 the week an AI model first writes "
    "its own trading bot and refuses to share the code."
)


def validate(text: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-180 chars, one line, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > 180:
        raise ValueError("entry must be at most 180 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
