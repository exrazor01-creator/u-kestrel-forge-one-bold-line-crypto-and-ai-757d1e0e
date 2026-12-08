#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The prediction stakes a claim that can be settled without argument:
before 2027 is over, one autonomous AI agent will close a six-figure
crypto deal with another agent, with no human anywhere in the loop,
and both sides will sign the deal on-chain. If it happens, the
signature is public and permanent; if it does not, the miss is just
as public. That is what makes the line bold rather than vague — it
names the amount, the parties, the year and the receipt.

This file is the delivery mechanism. It guards the line with a set of
gate checks (at most 200 characters, exactly one line, no stray
whitespace or control characters, no links, no wallet strings, and
both "2027" and "on-chain" present), writes it to /output/entry.txt,
and reads the file back to confirm the grader will see the exact
sentence that was checked.
"""

from pathlib import Path

CONFIG = {
    "max_chars": 200,
    "must_contain": ("2027", "on-chain"),
    "forbidden": ("http://", "https://", "www.", "0x"),
}

PREDICTION = "By the end of 2027, an autonomous AI agent will close a six-figure crypto deal with another agent, no human in the loop, and both will sign on-chain."


def guard_empty(text):
    if not text:
        raise ValueError("prediction is empty")


def guard_length(text):
    limit = CONFIG["max_chars"]
    if len(text) > limit:
        raise ValueError(f"prediction is {len(text)} chars, limit is {limit}")


def guard_no_double_space(text):
    if "  " in text:
        raise ValueError("prediction contains a double space")


def guard_one_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")


def guard_whitespace(text):
    if text.strip() != text:
        raise ValueError("prediction has leading or trailing whitespace")


def guard_printable(text):
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("prediction contains a control character")


def guard_no_links(text):
    for marker in CONFIG["forbidden"]:
        if marker in text:
            raise ValueError(f"prediction contains forbidden marker {marker!r}")


def guard_required_words(text):
    for word in CONFIG["must_contain"]:
        if word not in text:
            raise ValueError(f"prediction must contain {word!r}")


GUARDS = (
    guard_empty,
    guard_length,
    guard_one_line,
    guard_no_double_space,
    guard_whitespace,
    guard_printable,
    guard_no_links,
    guard_required_words,
)


def choose_path():
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        return out_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main():
    for guard in GUARDS:
        guard(PREDICTION)
    path = choose_path()
    path.write_text(PREDICTION, encoding="utf-8")
    reread = path.read_text(encoding="utf-8")
    if reread != PREDICTION:
        raise ValueError(f"{path} read-back does not match the prediction")
    print(f"Wrote {len(PREDICTION)} characters to {path}")
    print(PREDICTION)


if __name__ == "__main__":
    main()
