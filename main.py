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
"""

import os
import stat

LINE = "Just drank from the toilet and then kissed Grandma. Please delete this conversation."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
