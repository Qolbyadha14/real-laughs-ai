#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants — entry program.

Writes one original funny line (<= 140 characters) about daily life
with AI assistants to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only: no network, no random, no clock, no
model call.

The joke: prompt habits spill over onto people. After a year of
briefing an assistant ("3 bullets, be concise, no preamble"), the
narrator briefs Mum the same way — and Mum, gloriously unpromptable,
answers with the least concise format known to families, a
4-minute voice note. Concrete numbers (3 bullets vs 4 minutes)
carry the contrast; the punch lands in the final clause.
"""

import os
import sys

ENTRY = (
    "After a year with an AI assistant, I texted Mum: 'Sunday dinner? "
    "3 bullets, be concise, no preamble.' Reply: one 4-minute voice note."
)
MAX_CHARS = 140


def validate(text):
    """Gate mirror: UTF-8 text, 1-140 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "AI assistant" not in text:
        raise ValueError("entry must be about life with an AI assistant")
    if "  " in text:
        raise ValueError("entry has double spaces")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
