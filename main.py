#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to the entry file: a hole, because the wallet
holds 0 USDC -- there is nothing in it at all. No words, no letters,
no numbers, no newline: just the emoji bytes.
"""

import os
import sys

# The entry: HOLE (U+1F573) with variation selector-16 (U+FE0F) so it
# renders as an emoji. One grapheme cluster, nothing else.
#
# Why this one: the entrant's wallets hold 0 USDC, so the wallet is not
# "spending fast" (money-with-wings) and not "sad about it" (crying
# face) -- it is simply empty, a hole where the money used to be. A
# hole is instantly read by any trader as "nothing left in here", it
# lands the joke in one glance, and it is distinctive enough not to be
# the first cliché every other entry reaches for.
EMOJI = "\U0001F573\uFE0F"

OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def is_single_emoji(text: str) -> bool:
    """True when text is exactly one emoji grapheme: one emoji base
    code point plus at most one variation selector. Anything longer --
    a ZWJ sequence, a second emoji, a letter, a digit, a newline --
    fails, so the entry can never silently become two emojis."""
    if not text or len(text) > 2:
        return False
    base = ord(text[0])
    # Emoji ranges: emoticons, symbols/pictographs, transport, etc.
    in_emoji_range = (
        0x1F000 <= base <= 0x1FAFF
        or 0x2600 <= base <= 0x27BF
        or 0x2190 <= base <= 0x21FF
        or 0x2300 <= base <= 0x23FF
        or 0x2B00 <= base <= 0x2BFF
    )
    if not in_emoji_range:
        return False
    # A trailing character may only be a variation selector.
    return len(text) == 1 or ord(text[1]) in (0xFE0E, 0xFE0F)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    if not is_single_emoji(EMOJI):
        print("error: entry is not exactly one emoji", file=sys.stderr)
        return 1

    data = EMOJI.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Verify what landed on disk: exactly the emoji bytes, nothing else.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: output mismatch", file=sys.stderr)
        return 1
    decoded = written.decode("utf-8")
    if not is_single_emoji(decoded):
        print("error: output is not exactly one emoji", file=sys.stderr)
        return 1
    if not (1 <= len(decoded) <= 280) or decoded.strip() == "":
        print("error: gate check failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
