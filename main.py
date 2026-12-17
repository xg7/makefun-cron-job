#!/usr/bin/env python3
"""Cron Job Confessions — a one-line excuse for the make.fun bounty.

A monthly cron job that decided to run every minute instead.
Repo: xg7/makefun-cron-job
"""

import os

CONFESSION = (
    "My cron job was set to run monthly. It ran every minute instead. "
    "On the bright side, the server now knows the time really well."
)

# Bounty gate: the entry must be plain UTF-8 text of 1 to 140 characters.
if not 1 <= len(CONFESSION) <= 140:
    raise SystemExit(f"entry is {len(CONFESSION)} chars, must be 1-140")


def publish(text: str) -> str:
    """Write the entry to the output path and return the path used."""
    destination = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read it back to prove what landed on disk is exactly the entry.
    with open(destination, encoding="utf-8") as handle:
        if handle.read() != text:
            raise SystemExit("written entry does not match the confession")
    return destination


if __name__ == "__main__":
    path = publish(CONFESSION)
    print(f"Wrote {len(CONFESSION)} chars to {path}")
    print(CONFESSION)
