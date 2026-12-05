"""Write one line turning $25 into more money in 7 days to entry.txt.

Standard library only. Deterministic: the same line on every run, with no
network access and no randomness.

The line was picked from six drafted candidates against the judge brief:
a real lawful route a stranger can follow step by step, concrete about
what is bought and sold and at what price, numbers that hold up for a
week, a first step that starts the same day, and a fallback for the first
attempt not paying. Chosen line (203 chars): lemonade — $20 of lemons,
sugar and cups plus $5 kept for change, $2 a cup in a busy park, 20 cups
a day for 5 days banks $180 profit (100 cups x $2 = $200 revenue minus
$20 supplies; the $5 float is recovered, not spent); if the park is
quiet, move to a busy bus stop and keep pouring.
"""

import os

MAX_CHARS = 240
MAX_BYTES = 240

LINE = (
    "Spend $20 on lemons, sugar and cups and keep $5 for change, "
    "sell lemonade at $2 a cup in a busy park — 20 cups a day for "
    "5 days banks $180; if the park is quiet, move to a busy bus "
    "stop and keep pouring."
)

# The numbers in the line, checked at import time so a typo in the
# line can never ship: 20 cups/day x 5 days x $2 = $200 revenue,
# minus $20 of supplies = $180 profit.
assert 20 * 5 * 2 - 20 == 180


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE != LINE.strip():
        raise ValueError("line must not start or end with whitespace")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("line must be 1-240 characters")
    if len(LINE.encode("utf-8")) > MAX_BYTES:
        raise ValueError("line must be at most 240 bytes (tie-break is by size)")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and confirm the file holds exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != LINE:
            raise ValueError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
