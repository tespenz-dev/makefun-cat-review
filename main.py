"""One-line entry for a make.fun bounty.

Writes the entry line to /output/entry.txt. Deterministic: fixed text,
no randomness, no network, no time.
"""

import os

ENTRY = 'He feeds me on time, but his 3 a.m. keyboard solos remain under review.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
