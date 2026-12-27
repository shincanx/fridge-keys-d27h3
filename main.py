"""Cold Hands, Warm Milk — a Monday excuse found at fridge temperature.

The joke is built from a small, lived-in domestic mystery rather than
another alarm clock quitting, snoozing itself, or filing for resignation.
Keys belong by the door, warm from a pocket; finding them cold in the
fridge, pressed against the milk, instantly implies a whole missing
Sunday night that the narrator cannot reconstruct. Giving the keys a
motive — hugging the milk "like it owed them money" — turns a misplaced
object into a tiny debt-collection scene, which is funnier than simple
forgetfulness because the keys suddenly look deliberate, almost smug.

Then the line escalates instead of explaining. Monday is not merely
delayed; it becomes a "hostage negotiation," so the narrator is no
longer late for ordinary reasons but bargaining with the day itself.
That final phrase also leaves the outcome unresolved: the keys have
been found, yet nothing is actually fixed. The comedy sits in that gap
between solving the mystery and still losing the morning, with cold
hands, warm milk, and a weekday that refuses to release its captive.

Craft note after a read-aloud pass: the sentence keeps one breath and
three beats — discovery, motive, escalation — so it lands as a single
excuse rather than a miniature story. "Ever since" stretches a fridge
door moment across the whole day, which makes Monday feel personally
involved instead of merely badly timed. No alarm appears at all; the
disaster is tactile and domestic, which keeps it clear of the crowded
snooze-button cluster while still explaining exactly why leaving home
has become a negotiation nobody trained for.
"""

import os
from pathlib import Path

LINE = "I found my keys in the fridge, hugging the milk like it owed them money, and Monday has been a hostage negotiation ever since."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
