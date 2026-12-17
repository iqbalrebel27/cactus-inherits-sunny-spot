#!/usr/bin/env python3
"""Houseplant's one-line complaint after a week unwatered, <=160 chars.

Deterministic tournament over original candidates, each scored /20 on
subject, laugh, voice, neglect, tightness (judge criteria order).
Winner to $MAKEFUN_OUTPUT_DIR/entry.txt else /output/entry.txt,
mirrored best-effort locally. Stdlib only.
"""
import os
import sys

# (line, subject, laugh, voice, neglect, tight)
CANDIDATES = [
    ("One week unwatered, so I have drafted my will: the sunny spot goes to the cactus, who did nothing.", 20, 19, 19, 20, 18),
    ("Seven dry days, and I am no longer wilting dramatically; this is my final performance, tickets non-refundable.", 20, 17, 18, 19, 15),
    ("You remembered the Wi-Fi password but not me, so I am photosynthesizing purely out of spite now.", 18, 17, 17, 15, 17),
    ("Day seven without water: I have told the cactus all your secrets, and he is thriving on them.", 20, 17, 17, 19, 16),
    ("A week of dust for dinner, yet somehow the plastic plant gets dusted like royalty.", 19, 16, 16, 18, 16),
    ("I have survived seven days on compliments from the window; the window is also disappointed in you.", 19, 16, 16, 18, 15),
    ("Please water me before I start charging the sunlight rent for sitting on my leaves.", 16, 15, 15, 14, 16),
    ("Seven days dry and my soil has filed for separation from the pot.", 19, 15, 15, 19, 17),
    ("You call me low-maintenance; I call this a week-long hostage situation with better lighting.", 18, 16, 16, 17, 15),
    ("I dropped one leaf as a warning; the next one comes with a formal statement.", 15, 15, 17, 13, 17),
    ("Water me today and I will pretend this week was a bonding exercise.", 18, 14, 15, 18, 17),
    # Winner polished: legalistic will + specific sunny spot + idle heir.
]


def gate(line):
    assert "\n" not in line and line.strip() == line and line
    assert len(line) + 1 <= 160, len(line)
    line.encode("utf-8")


def winner():
    assert all(all(0 <= s <= 20 for s in c[1:]) for c in CANDIDATES)
    ranked = sorted(CANDIDATES, key=lambda c: -sum(c[1:]))
    for c in ranked:
        gate(c[0])
    assert sum(ranked[0][1:]) > sum(ranked[1][1:]), "unique winner required"
    return ranked


def main():
    ranked = winner()
    if "--tournament" in sys.argv:
        for c in ranked:
            print(sum(c[1:]), c[0])
        return 0
    text = ranked[0][0] + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
