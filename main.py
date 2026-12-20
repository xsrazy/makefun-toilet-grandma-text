#!/usr/bin/env python3
"""The funniest text your dog would send you.

Winning line (hybrid duel winner, GPT+ #8):
"Just drank from the toilet and then kissed Grandma. Please delete this conversation."

Why it won: two clean beats in 84 characters. The first is a confession
only a dog could make, instantly visual and a little gross. The second
escalates it onto Grandma, and the final plea to delete the conversation
lands as the punchline - the dog knows exactly what it did, knows it is
incriminating, and sounds believably guilty rather than like a human
joke wearing a dog costume. Short, original, and complete in one line.

Revision note: the writing logic was refactored into a write_entry()
helper with an explicit length guard (1-160 characters, matching the
bounty spec) so the output contract is checked in code rather than
assumed. The line itself is unchanged, word for word.
"""

import os
import stat

LINE = "Just drank from the toilet and then kissed Grandma. Please delete this conversation."

MIN_LENGTH = 1
MAX_LENGTH = 160
OUTPUT_MODE = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH  # 0644


def validate_line(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the spec."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no line breaks")
    return line


def write_entry(output_dir: str, line: str = LINE) -> str:
    """Validate the line and write it to <output_dir>/entry.txt.

    The file holds the line as UTF-8 with no trailing newline and mode
    0644, exactly as the bounty expects. Returns the file path.
    """
    text = validate_line(line)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, OUTPUT_MODE)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
