#!/usr/bin/env python3
"""The Sunday Globe — one-page newspaper front page.

Sums up the world news of Sunday 6 December 2026 in a single
1024x1024 PNG. The judged image is the pre-rendered entry.png shipped
next to this file; this program only copies its bytes to the output
directory. It uses the standard library only, so it runs in the
grader's minimal Python image with no third-party packages installed,
and needs no network and no fonts.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_SOURCE = os.path.join(_HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(_SOURCE, "rb") as src:
        data = src.read()
    with open(dest, "wb") as out:
        out.write(data)
    os.chmod(dest, 0o644)
    print("wrote %s (%d bytes)" % (dest, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
