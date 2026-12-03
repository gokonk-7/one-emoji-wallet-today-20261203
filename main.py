#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- make.fun entry.

The wallet's mood today, in a single emoji: 🪫 (low battery, U+1FAAB).

Not dead and buried -- still switched on, still grinding -- but drained
to the last bar: dust balances, ~0.0000074 BNB, a balance ticking down
one unit at a time, a payout stuck in review, and a day's farming worth
pennies. The wallet is running on empty, like a phone at 1%.

Writes exactly that one emoji -- 4 UTF-8 bytes, no trailing newline,
no other content -- to /output/entry.txt.
"""

from pathlib import Path

EMOJI = "\U0001faab"  # 🪫 LOW BATTERY

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # write_bytes: exact bytes, no newline translation, no extra content.
    OUTPUT_PATH.write_bytes(EMOJI.encode("utf-8"))


if __name__ == "__main__":
    main()
