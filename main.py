#!/usr/bin/env python3
"""One-line excuse from a toaster that burned its owner's breakfast.

Draft notes for this specific entry:
1. The brief wants exactly one English line, at most 160 characters.
2. It must sound like the toaster itself speaking in first person.
3. A generic accident joke ("oops, my coils slipped") would be forgettable.
4. The strongest angle is a specific grudge held by a specific appliance.
5. Rejected: blaming the bread for being too thick or too pale.
6. Rejected: a robot-uprising line, because every appliance entry uses it.
7. Rejected: puns on "toast" and "crumb" as the whole joke; too easy.
8. Rejected: the toaster claiming it was asleep; no petty motive there.
9. Considered the dial: owners always blame setting 4 after choosing it.
10. Considered frozen bread: forcing a frozen bagel in is a real owner sin.
11. Considered abandonment: owners wander off mid-toast and act surprised.
12. Considered the crumb tray: nobody empties it, and that is a true grudge.
13. Stacking all three owner sins makes the burning feel earned, not random.
14. The shower detail gives the toaster time alone with its resentment.
15. "Since March" is the concrete petty detail; a date beats "forever".
16. The punchline sits in the back half, after the list of provocations.
17. "I held it down" admits intent, which is funnier than an accident.
18. Final line checked by running the program: 149 characters, under 160.
19. No title, no surrounding quotes, and no explanation in the output.
20. Output goes to /output/entry.txt when available, else beside main.py.
"""

from pathlib import Path

LINE = (
    "You cranked me to 4, jammed in a frozen bagel, and left for a shower, "
    "so I held it down till it was black — for the crumb tray untouched since March."
)


MAX_CHARS = 160


def main() -> None:
    if "\n" in LINE or len(LINE) > MAX_CHARS:
        raise ValueError(f"entry must be one line of at most {MAX_CHARS} characters")
    output_dir = Path("/output")
    if output_dir.is_dir():
        target = output_dir / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
