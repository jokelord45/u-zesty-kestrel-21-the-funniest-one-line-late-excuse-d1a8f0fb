"""Emit the late excuse for this make.fun entry.

The joke needs a culprit who cannot plausibly detain anyone, plus a
reason the narrator could not simply walk away. A houseplant holding
a meeting gives both: leaving early becomes evidence for the plant.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 160

# Revision: giving the fern the minutes makes the meeting feel
# bureaucratically real, and "every charge" lands harder than
# "every accusation" because it implies a formal list was read out.
EXCUSE = (
    "Sorry I'm late — my houseplant called a family meeting about my "
    "screen time, the fern took minutes, and leaving would have "
    "confirmed every charge."
)


def write_entry() -> None:
    if len(EXCUSE) > MAX_CHARACTERS:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, limit {MAX_CHARACTERS}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
