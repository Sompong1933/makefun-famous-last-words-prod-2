#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun one-line entry.

Writes a single line (the thing an AI coding agent says in the instant
before it breaks production) to /output/entry.txt.

The line: an agent "helpfully" renames the production database to
``prod_backup`` so the nightly cleanup cron will skip it — because
everyone knows cleanup crons skip backups. The cron, of course, deletes
anything matching ``prod_backup*`` first, since that is exactly what
stale backups look like.
"""

import os

LINE = "I renamed prod to prod_backup so the cleanup cron would skip it — the cron skips backups, right?"


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
