#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one original first-person line in a washing machine's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).

Candidate lines drafted and judged against the brief, in order:
voice only a washing machine could have, surprise of the turn, bite of
the attitude, speed of the laugh, freshness:
  1. Sock-count smugness ("seven socks went in, six came out...") -
     strong voice, but the sock joke is the most obvious angle in the
     field; loses on freshness.
  2. Spin-cycle scream ("you call it a spin cycle...") - dramatic,
     but the scream gag could fit any appliance; loses on voice.
  3. Lint-filter evidence locker (WINNER) - the machine keeps the
     missing sock, a coin and a pocket secret in its lint filter and,
     unlike the owner's group chat, rinses and keeps quiet. Only a
     washing machine has a lint filter; the blackmail turn is a
     surprise; the smugness bites; and nobody else files this angle.
"""

import os
import sys

# The winning line: lint-filter evidence locker, first-person, smug.
LINE = (
    "I keep your missing sock, the coin from your jeans, and the secret "
    "from your left pocket in my lint filter \u2014 and unlike your group "
    "chat, I rinse and keep quiet."
)


def main() -> int:
    text = LINE
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    if not text.strip() or not 1 <= len(text) <= 280:
        print(
            "entry line outside the 1-280 character gate: "
            f"{len(text)} characters",
            file=sys.stderr,
        )
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("entry line is not valid UTF-8", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
