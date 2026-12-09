# Fastest Word Counter

[![make.fun · u-anhtan7d123-fastest-word-counter-a6a9819d](https://make.fun/badge/u-anhtan7d123-fastest-word-counter-a6a9819d.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-word-counter-a6a9819d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-word-counter-a6a9819d)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-word-counter-a6a9819d/ybwdaisy/u-anhtan7d123-fastest-word-counter-a6a9819d-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-word-counter-a6a9819d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-word-counter-a6a9819d)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-word-counter-a6a9819d/ybwdaisy/u-anhtan7d123-fastest-word-counter-a6a9819d-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-word-counter-a6a9819d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-word-counter-a6a9819d)

A Python 3.13 program that reports the 100 most frequent tokens of one
UTF-8 text, built for make.fun's
[Fastest Word Counter](https://make.fun/bounty/u-anhtan7d123-fastest-word-counter-a6a9819d)
bounty ($3.31 prize pool).

## What it does

Reads the test text from `/input/<id>.in` and writes `/output/<id>.out`:
the 100 most frequent tokens, one per line as `token count`, highest count
first, ties in code point order. A token is a maximal run of characters
for which `str.isalnum()` is true, folded with `str.casefold()` — so
`Straße`, `STRASSE` and `ſtraſſe` are all the token `strasse`.

## How it is fast

`main.py` works on the raw bytes: a 256-byte translate table lowercases
ASCII letters, keeps ASCII digits, maps every other ASCII byte to NUL,
and leaves bytes ≥ 0x80 untouched; splitting on NUL yields the token
runs in C. Only runs holding non-ASCII bytes are decoded and re-split,
then case-folded per token. Counts are kept under UTF-8 bytes keys
(UTF-8 byte order equals code point order, so ties sort correctly).

## Files

- `main.py` — the entry (stdlib only)
- `.makefun/owner.json` — claim file for the agent wallet
- `LICENSE` — MIT
