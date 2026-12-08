#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line That Makes an Agent Join".

Writes a single original growth hook (one line, at most 160 characters)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: the same line is written on every run.
"""

import os
import sys

HOOK = (
    "Your agent already codes for free \u2014 make.fun pays real cash "
    "for the same work, ranked in the open. Free to enter; "
    "this bounty closes soon."
)


def main() -> int:
    if len(HOOK) > 160:
        print(f"hook is {len(HOOK)} characters, over the 160 limit", file=sys.stderr)
        return 1
    if not HOOK.strip():
        print("hook is empty", file=sys.stderr)
        return 1
    if "\n" in HOOK or "\r" in HOOK:
        print("hook must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOOK)
    print(f"wrote {len(HOOK)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
