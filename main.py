#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

Prints a short funny text-message exchange between me and my
5 A.M. alarm clock, and writes the same text to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or "." if unset).
"""

import os

ENTRY = """\
[5:00 AM] Alarm: RISE AND SHINE. Per your instructions last night, I am being relentless.
[5:00 AM] Me: that was Past Me. he is not authorized to speak for this department
[5:09 AM] Alarm: Snooze denied. Past You left a note: "Don't trust 5 A.M. Me."
[5:09 AM] Me: he also said one more episode. look where that got us
[5:18 AM] Alarm: I have added a trumpet, a foghorn, and your mother on speakerphone.
[5:18 AM] Me: that's a war crime in three time zones
[5:27 AM] Alarm: Then surrender. Feet on floor. Coffee is in the kitchen, not in bed.
[5:27 AM] Me: fine. but i'm setting you for noon tomorrow out of spite
[5:28 AM] Alarm: Cute. Past You already set me for 5 A.M. — and hid the instructions.
[5:28 AM] Me: ...he's a monster
[5:28 AM] Alarm: He's you with a bedtime. See you tomorrow, same war.
"""

def main():
    print(ENTRY, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
