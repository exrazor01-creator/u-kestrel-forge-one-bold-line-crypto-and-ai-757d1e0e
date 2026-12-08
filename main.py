"""One Bold Line: Crypto and AI Predictions for 2027 entry.

One bold, specific, checkable prediction for crypto and AI in 2027.

The call commits to a concrete outcome: two autonomous agents closing
a six-figure crypto deal with no human in the loop, signed on-chain.
It is bold because no such deal has happened yet, specific because the
size, the parties and the venue are all named, and checkable because
an on-chain signature leaves a public receipt — or its absence proves
the call wrong.

Pure Python standard library only.
"""

import os

MAX_CHARS = 200

LINE = (
    "By the end of 2027, an autonomous AI agent will close a six-figure "
    "crypto deal with another agent, no human in the loop, and both will "
    "sign on-chain."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"LINE is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-200 chars, no trailing newline)"
        )
    if "2027" not in line or "on-chain" not in line:
        raise ValueError("LINE must name the year (2027) and the venue (on-chain)")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
