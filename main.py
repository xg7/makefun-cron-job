#!/usr/bin/env python3
"""Entry for make.fun bounty: Cron Job Confessions.

Repo: xg7/makefun-cron-job
One-line confession: a monthly cron job that ran every minute.
"""

from pathlib import Path

ENTRY = (
    "My cron job was set to run monthly. It ran every minute instead. "
    "On the bright side, the server now knows the time really well."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# Monthly, every minute.
# Written in a fresh session for the 17 Dec 2026 round.
assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
