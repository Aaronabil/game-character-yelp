#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play entry: one funny line in a game character's voice.

Deterministic: the grader must get the same output every run, so the
line is fixed. Picked from five original candidates by scoring wit
first, then voice fit, then the twist.

Constraints: one line, at most 199 characters, game character reviewing the player. English, no links.
Stdlib only, no dependencies, no network, no model call.
"""

import os

# Scores are wit / voice / twist, each out of 10.
LINES = [
    # 7 / 8 / 7: AFK lava vivid, rage-quit ending common.
    "Two stars: brave in cutscenes, but he parks me AFK in lava and rage-quits when I need help.",
    # 9 / 9 / 9: re-read against the brief; potion hoarding versus a
    # tutorial-slime death while texting is the sharpest contrast.
    "One star: he hoards 99 potions for a final boss, then lets me die to a tutorial slime while answering a text.",
    # 8 / 8 / 7: relatable, less physical comedy.
    "Three stars: great aim, but he skips every cutscene then asks me what the story was.",
    # 7 / 8 / 6: repetition joke lands, trap detail generic.
    "One star: he respawns me into the same trap six times and calls it a strategy.",
    # 7 / 7 / 7: idle-in-town image sweet, stakes low.
    "Two stars: he dressed me like a legend, then left me idle in town for three weekends.",
]

BEST_INDEX = 1


def main() -> None:
    line = LINES[BEST_INDEX]
    assert "\n" not in line, "line must be one line"
    assert len(line) <= 199, "line must be at most 199 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
