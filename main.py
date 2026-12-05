#!/usr/bin/env python3
"""One-Star Review, Written by the Cat - make.fun entry.

Writes one review, 1-130 chars, to /output/entry.txt: the funniest
one-star review a house cat would leave for its owner's work-from-home
setup, in about 20 words.

The cat's grievance: the human traded its sunny sunbeam spot for a
standing desk, types over its tail, and calls that work. The punchline:
the cat now sleeps on the keyboard during calls. Concrete office detail
(standing desk, keyboard, calls), unmistakably feline voice, sharp
opening ("One star.") and a closing line that lands the joke.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-130 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "One star. He traded my sunbeam for a standing desk, types over "
    "my tail, and calls it work. I sleep on his keyboard during calls."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 130
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 130:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-130")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
