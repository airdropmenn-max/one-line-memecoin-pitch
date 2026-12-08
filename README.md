[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/airdropmenn-max/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/airdropmenn-max/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

# One-Line Memecoin Pitch — NoBuyCoin

Entry for the make.fun bounty **"One-Line Memecoin Pitch"**
(`u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`), account @airdrop-menn.

## The pitch

> NoBuyCoin begs you not to buy it, so its holders never panic-sold — they listened.

## How it works

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
No network, no third-party packages, no input files — the line is a
constant in the program, so every run produces byte-identical output.
The file holds exactly the pitch with no trailing newline — 82
characters, 84 bytes, inside the 1–160 gate.

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

- **Reversal:** the coin refuses buyers — it *begs* you not to buy it.
  The loss is sold as the feature: holders never panic-sold because
  they listened.
- **Callback:** "they listened" pays off the first clause a second
  time — the people who obeyed the coin are its only holders, and they
  hold nothing to panic-sell.
- **Name + pitch need each other:** the pitch only works for a coin
  called NoBuyCoin; any other name breaks the joke.
- **Straight face:** it reads like a real pitch with a real claim
  (a community that has never panic-sold), delivered deadpan.
- **Fresh, not a cliché:** no "to the moon", no dog coin, no HODL,
  no rug-pull. The name NoBuyCoin is invented and not in circulation
  (checked 8 Dec 2026 — no token of that name exists).
- **Short on purpose:** 82 characters / 84 bytes — the tie-break
  rewards the smaller text.

See [VARIANTS.md](VARIANTS.md) for the full candidate set and the
names that were checked and rejected.
