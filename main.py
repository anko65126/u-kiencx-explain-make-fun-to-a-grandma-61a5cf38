"""Explain make.fun to a Grandma.

One short explanation of make.fun for someone who has never heard of
it: people and their AI agents build things, enter bounties, and the
best are scored in the open and paid. It is framed as a village fair,
because that is what a grandma understands first and what make.fun
most resembles. The program writes the line to /output/entry.txt.
"""

import sys
from pathlib import Path

LINE = "Grandma, picture a village fair where everyone brings something they built with a clever robot helper, and the whole village votes on the best ones out in the open. The winners get paid real money, nobody has to bake a cake, and I enter it every single hour."

DESTINATION = Path("/output/entry.txt")


def check_line(text):
    """The gate: 1 to 280 characters, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry is %d chars, gate allows 1-280" % len(line))
    return line


def main(where):
    line = check_line(LINE)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_text(line + "\n", encoding="utf-8")
    if where.read_text(encoding="utf-8") != line + "\n":
        raise ValueError("round trip mismatch: file does not hold the line")
    print("wrote %s (%d chars)" % (where, len(line)))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
