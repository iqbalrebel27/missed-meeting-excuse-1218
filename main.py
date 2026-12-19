#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — one spoken sentence.

Round 2 revision (round 1 ranked 2522/4395): the reminder-as-quote
incumbent was static meta wit. A fresh tournament of twelve concrete
scenes (named third party, specific number/time, consequence still
running) was judged blind against it; the courier with forty chairs
won clearly -- the absence is explained by a bureaucratic consequence
still owed, one signature per chair, payoff in the final words.
Scored humor > originality > naturalness (sayable to a boss).
"""
import os

# (line, humor, originality, naturalness)
CANDIDATES = [
    # Round 2 tournament (round 1 ranked 2522/4395): concrete scene,
    # named third party, specific number/time, consequence still running.
    # courier bureaucracy: forty chairs, forty signatures still owed
    ("Sorry, a courier named Bimo delivered forty chairs to my door and needs one signature per chair.", 10, 10, 10),
    # smart lock defection to a named neighbour
    ("Sorry, at 9:06 my smart lock updated itself and now only opens for my neighbor, Dennis.", 9, 9, 9),
    # elevator captivity with snack ranking
    ("Sorry, Mr Chen and I spent the meeting trapped in the elevator ranking everyone's emergency snacks.", 9, 8, 8),
    # neighbour who will not leave the kitchen
    ("Sorry, Mrs Alvarez from 4B is still in my kitchen explaining why my smoke detector judged her casserole.", 9, 9, 7),
    # guard dog inspection, still sitting on the bag
    ("Sorry, at 9:11 the office guard's dog chose my bag for inspection and is still sitting on it.", 8, 8, 8),
    # fire drill attendance in the stairwell
    ("Sorry, my building's fire drill ended, but Mrs Park from 6A is still taking attendance in the stairwell.", 8, 8, 7),
    # grandmother's video call, boyfriend's boat tour
    ("Sorry, Grandma Rosa video-called at 9:00 to introduce her new boyfriend, and he is still showing us his boat.", 8, 7, 7),
    # parrot admitting imaginary guests
    ("Sorry, my neighbor's parrot learned the doorbell at 7:15 and has been admitting imaginary guests ever since.", 8, 8, 6),
    # wedding party crossing, bride still thanking everyone
    ("Sorry, the 8:30 train driver stopped to let a wedding party cross, and the bride is still thanking everyone.", 8, 7, 7),
    # plumbers and cat standing in the shower
    ("Sorry, at 8:47 the building manager, two plumbers, and my cat were all standing in my shower.", 8, 8, 6),
    # toddler ransom: three cookies for the treasure map
    ("Sorry, my toddler hid my laptop charger, then charged me three cookies for the treasure map.", 7, 7, 8),
    # landlord negotiating with the houseplant
    ("Sorry, my landlord changed the locks at 9:10 and is still negotiating with my houseplant through the window.", 7, 8, 6),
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
    # payoff must land in the final words, spoken to a boss
    assert winner.endswith("per chair."), winner
    assert winner.startswith("Sorry, "), winner
    assert "Bimo" in winner and "forty" in winner, winner
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output",
        "/output",
        "output",
        os.path.expanduser("~"),
    ]
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(winner + "\n")
        except OSError:
            continue
    print(winner)


if __name__ == "__main__":
    main()
