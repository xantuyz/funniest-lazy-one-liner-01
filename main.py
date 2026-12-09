#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single one-liner joke about laziness to <output_dir>/entry.txt.
Stdlib only, no network, no external files.
"""

import os
import sys

LINE = (
    "I asked my smart speaker to turn off the lights. "
    "It said the bulb wasn't compatible, "
    "so I just went to bed facing the wall."
)


def main() -> int:
    if len(sys.argv) > 1:
        output_dir = sys.argv[1]
    else:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    data = LINE.encode("utf-8")

    if len(LINE) > 200:
        print(
            f"error: one-liner is {len(LINE)} characters, "
            "over the 200-character limit; refusing to write entry.txt",
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        view = memoryview(data)
        while view:
            written = os.write(fd, view)
            view = view[written:]
    finally:
        os.close(fd)

    with open(path, "rb") as fh:
        if fh.read() != data:
            print(
                "error: self-check failed, entry.txt does not match the one-liner",
                file=sys.stderr,
            )
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
