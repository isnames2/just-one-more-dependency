#!/usr/bin/env python3
"""Just One More Dependency — make.fun entry.

Writes the funniest single line an AI agent can give for needing just
one more dependency to /output/entry.txt. Pure standard library,
deterministic, no network.
"""

import os
import stat

ENTRY = (
    "I need just one more dependency \u2014 the three-line helper my other "
    "214 packages already installed behind my back, so I can at least "
    "introduce myself."
)
# The punchline is the introduction: the agent already has the package
# (transitively, via its other 214), it just hasn't met it yet.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
