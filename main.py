"""One-line excuse for running late today.

Draft candidates, scored against the judge brief in order:
(1) genuinely funny late excuse, (2) unexpected, (3) memorable/quotable,
(4) vivid and specific, (5) tight, lands by the end of one sentence.

A. "My 4-year-old hid both my shoes and demanded two cookies plus a
   formal apology for the left one."
   Vivid and cute, but kid-hides-shoes is a familiar field entry.
B. "Grandma video-called at 6:47 to debut her dentures and refused
   to hang up till I rated her smile."
   Specific scene and a second person acting, but the payoff is soft.
C. "Dad locked me in a 6:47 'quick call' about his printer, then said,
   'Bring ink or don't come home.'"
   Ultimatum ending, though printer-dad is a well-worn trope.
D. "My landlord changed my lock at 7:03 and texted: 'Key's under the
   mat. Bring rent, not excuses.'"
   Exact time, a second person who acts and issues an ultimatum, and a
   quotable final beat that turns the excuse back on the speaker.
"""

import os

# Revision round: candidate A reads cute but familiar, and its joke is
# spent by "two cookies". Candidate D wins on criteria 2 and 3: a lock
# changed at an exact minute is unexpected, the quoted text is the part
# a reader repeats, and "Bring rent, not excuses" ends on an ultimatum
# from a second person instead of a static image. It also stays under
# ~100 characters, which helps the smaller-text tie-break.
LINE = (
    "My landlord changed my lock at 7:03 and texted: "
    "'Key's under the mat. Bring rent, not excuses.'"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
