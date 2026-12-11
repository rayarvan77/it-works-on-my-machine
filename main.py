#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single funny line — the excuse that comes right after
"it works on my machine" when it very clearly does not work anywhere
else — to /output/entry.txt. Deterministic, Python 3.13 standard
library only.
"""

import os

# The entry: one line, 158 characters. Three concrete culprits (the
# March .env, the 2 a.m. hotfix, a cache with a history) plus the exact
# hour and the exact person who can never clear it again.
LINE = "It works on my machine \u2014 because mine is the only laptop still on the March .env, the 2 a.m. hotfix, and a cache last cleared by the intern who quit in April."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1-200 characters")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: read back what we wrote and confirm the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content differs from the line"
    assert 1 <= len(written) <= 200, "entry.txt fails the 1-200 char gate"
    print(LINE)


if __name__ == "__main__":
    main()
