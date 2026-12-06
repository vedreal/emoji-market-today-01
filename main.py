#!/usr/bin/env python3
"""One Emoji for the Market Today (make.fun bounty
u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7).

Writes exactly one emoji to /output/entry.txt and nothing else.

The pick: ROBOT FACE (U+1F916).

Why this glyph, for 6 December 2026: Bitcoin is ~$43,360 after a day low of
$40,832.87, down ~29% in a week, a worse weekly fall than the FTX-collapse
week, with $3.7B of liquidations in 24 hours and a record $4B of realized
losses. The trigger was not a hack or a bankruptcy. On 2 December the NSA,
the White House cyber office and CISA jointly urged faster migration to
post-quantum cryptography, after recent AI-company findings. The market is
panicking about a machine that does not exist yet: a future quantum computer
breaking Bitcoin's cryptography someday. Bitcoin, the "future of money", got
killed by the future. The robots did it.
"""

import os

EMOJI = "\U0001F916"  # ROBOT FACE, a single emoji, one character, 4 bytes UTF-8


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check against the gate: exactly one character, valid UTF-8,
    # not whitespace, well inside the 1-280 character cap. Deterministic:
    # no randomness, no network, no clock, so every run is byte-identical.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI and len(written) == 1 and not written.isspace()
    assert len(written.encode("utf-8")) == 4


if __name__ == "__main__":
    main()
