#!/usr/bin/env python3
"""Call the Bitcoin number — writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, offline, no network, no secrets.
"""
import os

# Named parts of the single-line call (gate 1-280 chars).
# Number: definite Bitcoin price for 00:00 UTC on 8 December 2026.
CALL = "$46,200 at 00:00 UTC on 8 December 2026:"
# Reason: one sentence naming the causal chain (leverage flush, oversold
# RSI, dip-buying at $44,000, short-covering through the $45,400 high).
REASON = (
    "after the $40,833 flush wiped $3.8B of leverage and RSI hit 15, "
    "dip buyers defend $44,000 and short-covering through the $45,400 "
    "high lifts price to the $46,200 shelf ahead of Fed week."
)

MIN_CHARS = 1
MAX_CHARS = 280


def build_entry():
    """Assemble the entry line from its named parts."""
    parts = [CALL, REASON]
    for part in parts:
        if not part or not part.strip():
            raise ValueError("entry part must not be blank")
        if "\n" in part or "\r" in part:
            raise ValueError("entry part must be a single line")
    return " ".join(parts)


def validate(text):
    """Enforce the competition gate: one non-blank line, 1-280 chars, UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    # Gate requires UTF-8 text: the written bytes must round-trip exactly.
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise ValueError("entry must be valid UTF-8")
    if len(raw) > MAX_CHARS:
        raise ValueError("entry must fit the gate in bytes too")
    # Judge criterion 1: the call must pair a definite price number with
    # its moment — refuse to emit a numberless or dateless line.
    if "$" not in text or "8 December 2026" not in text:
        raise ValueError("entry must name a price number and its moment")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(build_entry())
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
