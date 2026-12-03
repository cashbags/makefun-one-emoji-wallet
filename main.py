"""One-emoji wallet entry for make.fun.

Writes exactly one emoji to /output/entry.txt: HOLE (U+1F573), the wallet as
a black hole -- money goes in and never comes out. No words, no letters, no
numbers, no second emoji, no trailing newline. One code point, 4 bytes UTF-8.

Why this emoji (pairwise tournament vs the obvious lanes, judged under the
competition's five criteria in strict order): a face (melting, tearful) shows
a reaction, not the wallet; a battery or a headstone needs a beat of metaphor
or a generic "dead" gag. A hole IS the wallet: the money vanishes into it,
which every trader understands in one glance. Full bracket: CANDIDATES.md in
the bounty directory; design: DESIGN.md.

Verified replay: /output/entry.txt sha256
9976a2eb14c999175df0c90bcef4b87817f0ea8f2aa91852b8d7989ebdd338ce (4 bytes),
identical across two local runs before this comment was added.
"""

import os

EMOJI = "\U0001F573"  # HOLE -- the wallet as a black hole

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def main():
    assert GATE_MIN_CHARS <= len(EMOJI) <= GATE_MAX_CHARS
    assert EMOJI == EMOJI.strip()
    assert EMOJI.isprintable()
    data = EMOJI.encode("utf-8")
    assert len(data) == 4
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
