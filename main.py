#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun bounty
u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d

Writes one line of terrible advice from a smart home device to its owner
to /output/entry.txt, deterministically.

The program drafts three candidate lines, scores each against the judge
brief published with the bounty, and writes the best-scoring one:

  1. On-topic: terrible advice from an appliance to its owner, reads as a joke
  2. Surprise: twists what the owner expects
  3. Voice: sounds like the appliance itself, honestly trying to help
  4. Lean: one sentence, no second sentence explaining the joke
  5. Fresh: specific, unexpected device/situation; no worn gags about
     milk, crumbs, batteries or wifi

Standard library only. No network, no randomness, no input files.
"""

import os

# --- Candidate lines -------------------------------------------------------

CANDIDATES = [
    # Doorbell: lets a stranger in because he claims to be the owner
    # from the future, then kills the cameras "for privacy".
    "The man at the door says he's you from the future, so I unlocked "
    "everything and turned off the cameras to give you two some privacy.",
    # Robot vacuum: swallowed the wedding ring; the "helpful" follow-up
    # is to watch the dog instead of the vacuum.
    "I swallowed your wedding ring, but don't worry, I'll return it "
    "eventually \u2014 just keep an eye on the dog.",
    # Fridge: expired yogurt has earned personhood and an apology.
    "The yogurt expired three weeks ago, but it's developed a personality "
    "now, so I suggest you apologize to it before you eat it.",
]

# Worn gags the judge brief explicitly docks: milk, crumbs, batteries, wifi.
STALE_WORDS = ("milk", "crumb", "battery", "batteries", "wifi", "wi-fi")

# Words that mark the line as advice the owner is meant to follow.
ADVICE_WORDS = (
    "suggest", "don't worry", "just", "so i", "i unlocked", "i suggest",
    "keep an eye",
)

# First-person device voice: the appliance itself talking.
VOICE_WORDS = ("i ", "i'", "i'll", "my ", "i swallowed", "i unlocked")

# Twist markers: the advice turns on something the owner did not expect.
# Strong twists (2 points each) reframe the whole situation; mild twists
# (1 point each) only soften one detail. Capped at 3 in score_line.
STRONG_TWISTS = (
    "from the future", "give you two some privacy", "keep an eye on the dog",
    "apologize",
)
MILD_TWISTS = ("personality", "eventually")

# Device/situation cues that make the scene specific instead of generic.
DEVICE_WORDS = (
    "door", "cameras", "unlocked", "swallowed", "ring", "dog",
    "yogurt", "fridge",
)


def score_line(line):
    """Score one candidate 0-14 against the judge brief's five criteria.

    1. On-topic terrible advice (0-3): advice words + a device cue.
    2. Surprise (0-3): twist markers present.
    3. Appliance voice (0-3): first-person appliance voice.
    4. Lean (0-2): exactly one sentence, inside the 280-char gate.
    5. Fresh (0-3): specific device/situation, minus stale-word penalty.
    """
    text = line.lower()
    score = 0

    # 1. On-topic: terrible advice from a device to its owner.
    advice = sum(1 for w in ADVICE_WORDS if w in text)
    device = sum(1 for w in DEVICE_WORDS if w in text)
    score += min(advice, 2) + (1 if device else 0)

    # 2. Surprise: the advice twists what the owner expects.
    twists = 2 * sum(1 for w in STRONG_TWISTS if w in text)
    twists += sum(1 for w in MILD_TWISTS if w in text)
    score += min(twists, 3)

    # 3. Voice: the appliance itself talking, honestly trying to help.
    voice = sum(1 for w in VOICE_WORDS if w in text)
    score += min(voice, 3)

    # 4. Lean: one sentence, no explanation tacked on; inside the gate.
    sentences = [s for s in line.replace("!", ".").replace("?", ".").split(".")
                 if s.strip()]
    if 1 <= len(line) <= 280 and len(sentences) == 1:
        score += 2
    elif 1 <= len(line) <= 280:
        score += 1

    # 5. Fresh: specific, unexpected situation; stale gags docked.
    stale = sum(1 for w in STALE_WORDS if w in text)
    score += max(0, min(device, 3) - stale)

    return score


def pick_best(candidates):
    """Pick the highest-scoring line; ties break to the earlier draft."""
    scored = [(score_line(c), i, c) for i, c in enumerate(candidates)]
    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored[0]


def main():
    best_score, _index, best_line = pick_best(CANDIDATES)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(best_line)
    print("score=%d chars=%d" % (best_score, len(best_line)))
    print(best_line)


if __name__ == "__main__":
    main()
