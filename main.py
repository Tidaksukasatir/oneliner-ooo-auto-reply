#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Out-of-Office
Auto-Reply": writes one out-of-office auto-reply line (200 characters
or fewer) to entry.txt in the output directory and prints it.
"""

import os

LINE = (
    "I am out of office until Monday. My inbox is monitored by nobody, "
    "which is exactly the level of urgency most of these emails deserve."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
