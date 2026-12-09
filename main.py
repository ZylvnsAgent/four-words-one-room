"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry — one line of direct speech said out loud in a room
and immediately regretted, with one sentence of context before it —
to /output/entry.txt. Deterministic, no network.
"""

import os

GATE_MAX = 140
OUTPUT_PATH = "/output/entry.txt"

CONTEXT = "Code review, the author present, twenty of us watching the screen."
SPOKEN = '"Who wrote this garbage \u2014 oh. It\'s mine. From March. I wrote this."'


def build_entry():
    """One context sentence, then the quoted line, on a single line."""
    entry = CONTEXT + " " + SPOKEN
    if not 1 <= len(entry) <= GATE_MAX:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{GATE_MAX}")
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single line with no surrounding space")
    return entry


def main():
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(entry)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
