# SPDX-License-Identifier: MIT
"""One excuse from an alarm clock that did its job.

The alarm speaks for itself, a little wounded: it rang on time,
exactly as set. It did not fail to wake its owner -- the owner
absorbed the ringing into a dream, demoted it to background
music, and slept on inside a morning where he was already at
work. One clean joke, told in the alarm's own voice.
"""

import os
import sys

LIMIT = 160

# The beats of the excuse, in the order the alarm pleads them.
CLAIM = "I promise I rang at seven o'clock this morning"
TWIST = "but you simply turned my ringing into background music for a dream"
PUNCH = "where you had already arrived at work."


def build_text() -> str:
    """Assemble the claim, the twist, and the punch."""
    return f"{CLAIM}, {TWIST} {PUNCH}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (CLAIM, TWIST, PUNCH):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if "rang" not in text or "dream" not in text:
        raise ValueError("the excuse must ring, then be dreamed away")
    if not text.endswith("already arrived at work."):
        raise ValueError("the laugh must land in the last words")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
