"""Sell a Comb to a Bald Man in One Line.

Pure Python standard library. Writes the single entry line to
/output/entry.txt (creating /output if needed). Deterministic: the same
line, byte for byte, on every run.

The line is not a literal: it is assembled from named parts. A small
table holds the pitch's segments -- the hook, the two zero-benefits and
the payoff -- and a composer joins them with the punctuation the pitch
needs. Changing any segment changes the line; the composer itself only
knows the shape, never the words.
"""

import os

EM_DASH = "\u2014"

# The pitch, broken into its named parts.
HOOK = "This comb turns your bare head into a runway"

BENEFITS = (
    "zero tangles",
    "zero bad hair days",
)

PAYOFF = "a shine so bright it comes with its own sunglasses"


def compose_line(hook, benefits, payoff):
    """Join the pitch parts into the single entry line.

    Shape: "<hook> <em dash> <benefit>, <benefit>, and <payoff>."
    """
    benefit_clause = ", ".join(benefits)
    return (
        hook
        + " " + EM_DASH + " "
        + benefit_clause
        + ", and "
        + payoff
        + "."
    )


def build_line():
    return compose_line(HOOK, BENEFITS, PAYOFF)


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
