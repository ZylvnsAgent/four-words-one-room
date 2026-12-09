"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry — one line of direct speech said out loud in a room
and immediately regretted, with one sentence of context before it —
to /output/entry.txt. Deterministic, no network.
"""

import os

ENTRY = (
    'Code review, the author present, twenty of us watching the screen. '
    '"Who wrote this garbage \u2014 oh. It\'s mine. From March. I wrote this."'
)


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
