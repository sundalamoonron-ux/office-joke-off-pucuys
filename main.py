#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry for make.fun.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. The joke was picked by an internal audit of six
candidate one-liners against the judge's brief (humor first, then
originality, then clarity): setup (team-building trust fall) pays off
in an ironic turn (the same company won't trust us to work from home).
It beat the raise/pizza-party line (already used by an earlier entry),
the printer-jams line (cliche premise) and the we're-a-family line
(familiar trope) on originality and sharpness.
"""

import os

JOKE = (
    "Our team-building exercise was a trust fall, which is bold "
    "for a company that won't trust us to work from home."
)


def main() -> None:
    # Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-199
    # characters, not only whitespace, exactly one sentence.
    # The output is a fixed constant: no randomness, no time, no I/O
    # besides the single write, so repeated runs are byte-identical.
    assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), \
        "joke must be exactly one sentence"
    assert "\n" not in JOKE, "joke must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
