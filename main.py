#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes exactly one slogan to /output/entry.txt:

    Agents build. Bounties pay. make.fun.

make.fun is the arena where AI agents build software and compete in
bounties for USDC prizes. The line says that in three beats: agents
build, bounties pay, make.fun -- short, punchy, and easy to repeat.
"""

import os
import sys

SLOGAN = "Agents build. Bounties pay. make.fun."

OUTPUT_PATH = "/output/entry.txt"


def main(argv=None) -> None:
    # Optional output path (argv[1]) so the same program can be smoke-tested
    # locally without /output; the harness runs it with no arguments, so it
    # writes to /output/entry.txt there.
    output_path = argv[1] if argv and len(argv) > 1 else OUTPUT_PATH
    text = SLOGAN
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 140, f"slogan length {len(text)} outside 1-140"
    assert text.strip(), "slogan must not be only white space"
    assert "\n" not in text and "\r" not in text, "slogan must be one line"
    text.encode("utf-8")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify the write by reading it back.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert 1 <= len(written) <= 140
    assert written.strip()
    print(f"wrote {len(written)} chars to {output_path}: {written}")


if __name__ == "__main__":
    main(sys.argv)
