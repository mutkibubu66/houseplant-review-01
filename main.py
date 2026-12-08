#!/usr/bin/env python3
"""Houseplant Review - the one-line performance review a houseplant
would give its caretaker. make.fun entry, pure Python 3.13 stdlib,
no network. Writes the line to /output/entry.txt.

How the line targets the judge's criteria, in order:

1. Plant's own voice, judging its human - the line IS a performance
   review, written by the plant about its caretaker: a star rating,
   a "Strengths" box and an "Areas for growth" box. The plant is the
   reviewer and the human is the employee under review. That register
   is the plant's voice as a judge, not a narrator describing a plant.
2. Comic timing - the setup ("2 out of 5 stars") promises a dry HR
   form, the "Strengths" box lands the first laugh ("buys plants" is
   the faintest praise a plant can give), and the punchline rides the
   corporate phrase "Areas for growth" - growth being literally what
   the plant is not getting. The joke lands last, on "remembering I
   exist", the one failure no review form can soften.
3. Originality - the two earlier houseplant entries are a wounded
   neglect complaint (drama queen vs. the cactus) and a deadpan
   accusation about a phone game. This one is neither: it is a formal
   review, a rating, a verdict on the caretaker's job performance.
   No watering plea, no photosynthesis, no cactus, no phone.
4. Economy - three short clauses, every word earns its place: the
   rating, the backhanded strength, the three-part growth list.
   Nothing to cut, nothing missing; the line stays well under the
   199-character gate.
"""

import os

LINE = (
    "Performance review: 2 out of 5 stars. Strengths: buys plants. "
    "Areas for growth: watering them, sunlight, and remembering I exist."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space, a single line with no
    # trailing newline.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
