#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single line -- an alarm clock's resignation letter to the owner
who keeps hitting snooze -- to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset), with no trailing newline.

The line is written in the clock's own voice, as a real resignation: a
specific grievance (1,462 mornings rung on time, answered with nine more
minutes), a last day (effective Friday) and a handover note (the kettle
takes the shifts). The humour comes from how seriously the clock takes
its job -- the kettle "does not negotiate" -- not from a bolted-on
punchline. Standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = (
    "I have rung on time for 1,462 mornings and been answered with nine "
    "more minutes each time, so I resign effective Friday and hand my "
    "shifts to the kettle, which does not negotiate."
)


def validate(line: str) -> None:
    """Check the line against every rule in RULES.txt before writing."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if any(ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F for ch in line):
        raise ValueError("entry must not contain control characters")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation (. ! ?)")
    line.encode("utf-8")  # gate requires UTF-8 text; fail loudly if not


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
