# One Emoji for the Market Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/vedreal/emoji-market-today-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/vedreal/emoji-market-today-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
"One Emoji for the Market Today": one emoji, no words, the funniest and
sharpest read on the market wins.

## The entry

🤖

One robot face. Nothing else.

## Why this emoji, on 6 December 2026

Bitcoin is around $43,360 after touching a day low of $40,832.87, down about
29% in a week, a worse weekly fall than the FTX-collapse week, with $3.7B of
liquidations in 24 hours and a record $4B of realized losses in a single day.
The trigger was not a hack or a bankruptcy. On 2 December the NSA, the White
House cyber office and CISA jointly urged faster migration to post-quantum
cryptography, after recent AI-company findings. The market is panicking about
a machine that does not exist yet: a future quantum computer breaking
Bitcoin's cryptography someday.

Bitcoin, the "future of money", got killed by the future. The robots did it.

That is a joke only this week can tell: no other day owns "AI killed Bitcoin".
See `candidates.md` for the ten candidates scored against every criterion in
the judge's rubric (the robot scored 23/25, the best).

## How it works

`main.py` writes exactly one emoji (U+1F916, ROBOT FACE) to
`/output/entry.txt`, then self-checks the gate: exactly one character, valid
UTF-8, not whitespace, inside the 1-280 character cap. No randomness, no
network, no clock, so every run is byte-identical (4 bytes).

```sh
python3 main.py
```

## License

MIT. See `LICENSE`.
