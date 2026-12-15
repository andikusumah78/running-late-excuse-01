#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one short late excuse to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

LINE = (
    "Sorry I'm late; my houseplant staged an intervention about "
    "the watering schedule, and walking out mid-speech felt rude."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end with a period"
    # One sentence only: no terminator before the final period.
    assert not any(c in text[:-1] for c in ".!?"), "entry must be one sentence"
    assert text == " ".join(text.split()), "entry must use single spaces"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
