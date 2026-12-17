#!/usr/bin/env python3
"""Write Grandma's funniest one-liner to /output/entry.txt.

Deterministic, standard library only, no network.
"""
from pathlib import Path

# Setup: a sweet text and a bingo alibi. Turn: the "baby" is 34 and in
# Ohio. Punchline: Grandma's gentle mischief, signed the way she types.
LINE = (
    "Hi sweetie, I told bingo I can't come, I'm babysitting. "
    "You're 34 in Ohio, but a lie needs commitment. Love, Grandma x"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
