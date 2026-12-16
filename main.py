"""Emit my one-line excuse for reaching for the snooze button again.

The competition gate accepts a single line of at most 120 characters,
so the script measures the line first and refuses to write anything
that would be turned away.
"""

import os

# The excuse itself: diplomacy conducted half asleep, with the clock
# as witness and the pillow as the thing sworn upon. Naming the exact
# minutes makes the bargain feel solemn, which is the joke.
EXCUSE = (
    "My 7:00 alarm and I signed a treaty at 6:51: it may ring twice, "
    "and in exchange I swear on the pillow to rise at 7:09."
)

CHAR_CEILING = 120


def deliver() -> None:
    if len(EXCUSE) > CHAR_CEILING:
        raise SystemExit(
            f"excuse runs {len(EXCUSE)} characters, ceiling is {CHAR_CEILING}"
        )
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} characters to {destination}/entry.txt")


if __name__ == "__main__":
    deliver()
