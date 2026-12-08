#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default: ``output/entry.txt``).

The line targets the hallucinated-API failure mode: every library call
must carry its real signature copied from the installed package, and a
call whose package cannot be opened is marked UNVERIFIED instead of
being silently trusted.
"""

import os
from pathlib import Path

ENTRY = (
    "Every library call you write must carry its real signature from the "
    "installed package in a comment above it; if the package will not "
    "open, write UNVERIFIED above the call instead."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def main() -> None:
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(ENTRY)} is outside the "
            f"{MIN_LENGTH}-{MAX_LENGTH} character gate"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {len(ENTRY)} characters to {entry_path}")


if __name__ == "__main__":
    main()
