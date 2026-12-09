"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry — one line of direct speech said out loud in a room
and immediately regretted, with one sentence of context before it —
to /output/entry.txt. Deterministic, no network.
"""

import os

GATE_MAX = 140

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
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
