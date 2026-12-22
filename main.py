#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to entry.txt.

The tag returns a ring lost in a lake in 1974, then escalates:
the fish who kept it for 52 years now wants weekend custody.
"""
import os
from pathlib import Path

TAG_PARTS = (
    "To: Grandma.",
    "From: Grandpa.",
    "It's the ring from the lake, 1974.",
    "The fish kept it 52 years.",
    "He wants weekends.",
)


def build_tag(parts=TAG_PARTS):
    tag = " ".join(parts)
    if not 1 <= len(tag) <= 120:
        raise ValueError(f"tag length {len(tag)} outside 1..120")
    if "\n" in tag or tag != tag.strip():
        raise ValueError("tag must be one clean line")
    # Gate-shape checks: reads as a gift tag, exact year, punch last.
    if not tag.startswith("To: Grandma. From: Grandpa."):
        raise ValueError("tag must open with To/From")
    if "1974" not in tag or "52 years" not in tag:
        raise ValueError("tag must keep its exact details")
    if not tag.endswith("He wants weekends."):
        raise ValueError("tag must land the custody punch last")
    return tag


def main():
    tag = build_tag()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(tag, encoding="utf-8")
    print(f"wrote entry.txt ({len(tag)} chars)")


if __name__ == "__main__":
    main()
