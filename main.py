"""Print the thank-you entry stored next to this script.

The entry lives beside this file, so the path is resolved from
__file__ rather than the working directory — the script works from
anywhere, even on a read-only filesystem."""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
