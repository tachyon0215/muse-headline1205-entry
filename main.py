#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Headline From Crypto's Last Day": a real
newspaper headline in colon form whose joke is specific to crypto --
the blockchain survives as the world's most expensive way to lose a
password. Chosen over a bailout-irony headline (needs its setup
explained) and a 'final ledger balanced at zero' headline (an
accounting pun with no human cost). Deterministic: a fixed text, no
network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "Bitcoin Flatlines at Zero: Blockchain Declared World's Most Expensive Way to Lose a Password"
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if "\n" in body or not body.strip():
        raise ValueError("entry must be one non-empty line")
    if "Bitcoin" not in body or "Password" not in body:
        raise ValueError("entry must keep its headline terms")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
