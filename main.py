"""One line to my past self, sent back to just before that trade.

The bounty asks for exactly one line: the warning I would give myself
moments before the trade I would most like to undo. This program writes
that single line to /output/entry.txt, where the gate checks that it is
UTF-8 text of 1 to 280 characters and the judge compares it, pair by
pair, against the other entries.

The line is kept specific on purpose. Generic advice ("be careful",
"use a stop-loss") never stopped anyone at 2 a.m. What might have
worked is naming the exact moment: the hour, the leverage, the coin
named after a dog, and what the money actually was before it became a
screenshot in somebody else's group chat.
"""

import os

# The warning itself. One line, addressed to past me, naming the trade:
# the hour, the leverage, the coin, and whose money it really was.
LINE = (
    "Past me, put the phone down: that 2:47 a.m. 20x long on a coin "
    "named after a dog is not 'being early', it is next month's rent "
    "volunteering to become a stranger's liquidation screenshot."
)

# The gate accepts 1 to 280 characters of UTF-8, not only white space.
MAX_CHARS = 280


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if not line.strip():
        raise ValueError("the entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    """Write the one line to /output/entry.txt (creating /output)."""
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
