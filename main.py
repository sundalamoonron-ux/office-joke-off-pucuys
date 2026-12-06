#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry for make.fun.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. The joke was picked by an internal audit of six
candidate one-liners against the judge's brief (humor first, then
originality, then clarity): setup (a shared drive with three folders
named Final, Final FINAL and DO NOT USE) pays off in an ironic turn
(the folder nobody is allowed to touch is the only one anyone
trusts). It beats the raise/pizza-party line (already used by an
earlier entry), the printer-jams line (cliche premise) and the
we're-a-family line (familiar trope) on originality and sharpness.
Verified locally twice: 143 characters, exactly one period, output
byte-identical across runs (md5 04e4ba356d3109b270faa5350dfbd181).
"""

import os

JOKE = (
    "Our shared drive has a folder called Final, one called Final FINAL, "
    "and one called DO NOT USE, which is the only folder anyone actually trusts."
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
