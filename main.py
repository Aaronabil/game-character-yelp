"""Your game character's one-line Yelp review of you: pick the best candidate and write it out."""

import os

# Scoring notes (wit / voice / twist, each out of 5), re-ranked after a second read:
# 0: wit 3, voice 4, twist 3 - solid complaint, a bit generic.
# 1: wit 4, voice 4, twist 4 - the mismatched-armor detail is funnier than first scored.
# 2: wit 5, voice 5, twist 5 - hoards 99 potions for the final boss, dies to a tutorial slime, and the cause is answering a text; perfect escalation.
# 3: wit 3, voice 3, twist 4 - good fridge-pause twist, voice could sound more in-world.
# 4: wit 4, voice 5, twist 3 - strong character voice, softer punchline.
# Winner stays index 2: every gamer has lived exactly this betrayal.
CANDIDATES = [
    "One star: he runs me into walls for an hour, then blames the controls like I chose this life.",
    "One star: saved the kingdom twice, still gets dressed in mismatched armor because the stats are better.",
    "One star: he hoards 99 potions for a final boss, then lets me die to a tutorial slime while answering a text.",
    "One star: he paused mid-boss-fight to check the fridge, and I had to stand there getting stabbed politely.",
    "Two stars: great at grinding, terrible at remembering I need healing before the cutscene, not after.",
]

BEST_INDEX = 2
MAX_CHARS = 199


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= MAX_CHARS, f"line too long: {len(line)} > {MAX_CHARS}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
