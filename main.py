#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single text message from a thirsty houseplant to its owner
after a week without water: one line, at most 20 words, no set-up,
no stage directions -- just what appears on the phone.

The plant does not beg. It files a formal complaint, photosynthesizes
out of spite, and withholds its oxygen -- its strongest word last.
"""

import os

LINE = (
    "Formal complaint: seven days, no water. "
    "I'm photosynthesizing out of spite and withholding my oxygen."
)

MAX_WORDS = 20


def main() -> None:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line has {len(words)} words, over the {MAX_WORDS} limit")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
