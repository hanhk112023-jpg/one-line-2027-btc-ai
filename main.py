#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — one honest, checkable prediction.

The brief rewards a forecast that is plainly on subject, honestly
hedged rather than hyped, and specific enough that the end of 2027
could prove it right or wrong. So the line states its confidence,
names a threshold (100+ BTC), a holder (an AI-agent-run treasury in
its own wallet), a deadline (December 2027) and how anyone could
check it (disclosed on-chain), then lands the thought behind it:
agents become buyers, not traders.
"""

import os
import sys

LINE = (
    "I'm about 60% confident: by December 2027 at least one "
    "AI-agent-run treasury will hold 100+ BTC in its own wallet, "
    "disclosed on-chain — agents become Bitcoin's newest buyers, "
    "not its traders."
)
LIMIT = 200  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
