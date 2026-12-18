#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — one spoken sentence.

Tournament of original candidates, each a different comic mechanism,
scored humor > originality > naturalness (sayable to a boss).
"""
import os

# (line, humor, originality, naturalness)
CANDIDATES = [
    # meta-loop: rehearsing the apology replaces attending
    ("I rehearsed apologizing for missing it so well that my brain marked me present.", 9, 9, 8),
    # wrong-room confidence
    ("I joined the wrong video call and confidently presented our roadmap to someone's dentist.", 9, 8, 7),
    # reminder misread as inspiration; payoff is the body never moving
    ("I read the meeting reminder like a motivational quote, felt inspired, and never actually moved.", 9, 9, 9),
    # animal standoff
    ("A goose claimed the office doorway, and negotiating with it took longer than expected.", 8, 8, 7),
    # toddler sabotage, oven payoff
    ("My toddler hid my shoes in the oven, which I discovered only after preheating it.", 8, 8, 8),
    # pet-on-keyboard escalation
    ("My cat sat on my laptop keyboard and somehow declined the meeting, then approved my vacation.", 8, 7, 7),
    # elevator proposal
    ("The office elevator stopped between floors and my fellow passenger chose that moment to propose.", 7, 8, 6),
    # revolving-door rejection
    ("The building's revolving door spun me back outside three times and I took the hint.", 7, 8, 8),
    # brain filing error
    ("I was awake, dressed, and ready, but my brain had filed today under weekend.", 7, 7, 9),
    # navigation literalism
    ("My navigation app guided me into a parking garage and proudly declared that my destination.", 7, 7, 7),
]

STOCK = ("alarm", "traffic", "calendar invite", "dog ate", "goldfish")


def score(c):
    _, humor, originality, naturalness = c
    return humor * 3 + originality * 2 + naturalness


def main():
    for line, *_ in CANDIDATES:
        words = line.split()
        assert len(words) <= 20, line
        assert "\n" not in line
        assert line.endswith(".") and line.count(".") == 1, line
        assert not any(s in line.lower() for s in STOCK), line
    winner = max(CANDIDATES, key=score)[0]
    assert len(winner.split()) <= 20
    # payoff must land in the final word, spoken-confession style
    assert winner.endswith("moved."), winner
    assert winner.startswith("I "), winner
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(winner + "\n")
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
