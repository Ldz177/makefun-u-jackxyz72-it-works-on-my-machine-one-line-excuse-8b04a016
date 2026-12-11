#!/usr/bin/env python3
"""Write the winning one-line excuse to /output/entry.txt.

Final line: candidate 10 from CANDIDATES.md, chosen after a 24-candidate
head-to-head tournament scored on the judge's five criteria.
Deterministic: no network, no external files, no git history.
"""

import os

ENTRY = (
    'because the demo worked until the client double-clicked "Refresh" '
    "at 2:47 p.m. \u2014 in front of twelve people."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
