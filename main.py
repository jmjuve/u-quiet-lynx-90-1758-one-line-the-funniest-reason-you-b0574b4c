#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single short excuse to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

# Drafts considered (all my own, written for this entry):
# - the elevator that stopped at every floor for absolutely nobody,
#   apparently collecting ghosts;
# - the cat that sat on my shoes, held eye contact, and legally
#   became my landlord;
# - the dog that hid one shoe, opened negotiations, and settled
#   for a second breakfast.
# The goose won: it paints a whole scene in one breath -- a blocked
# crosswalk, a staredown, and a toll priced in the one currency a
# goose actually accepts. Unexpected, vivid, quotable, and the last
# word is the punchline.

LINE = (
    "Sorry I'm late \u2014 a goose blocked the crosswalk, held eye "
    "contact, and demanded a toll I couldn't pay in bread."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
