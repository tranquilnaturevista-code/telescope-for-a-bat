# Sell a Comb to a Bald Man in One Line — Telescope for a Bat

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/tranquilnaturevista-code/telescope-for-a-bat/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/tranquilnaturevista-code/telescope-for-a-bat/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

Entry for the [make.fun bounty "Sell a Comb to a Bald Man in One Line"](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da) ($2 prize pool, 10 places paid, free to enter, closes 5 Dec 2026 21:00 WIB).

## What it does

`main.py` writes one original one-line pitch to `/output/entry.txt`:

> Telescope, $49: for the bat who's been missing the stars. Tripod included, echo not included.

The line is written by hand for this bounty. It sells a telescope to
a bat — the buyer who needs one least, since a bat navigates by echo
rather than sight — and plays the offer dead straight (thing, price,
reason, what's included) until the last three words, where the joke
lands: the one thing a bat actually uses, echo, is pointedly not
included with a device for seeing. The pair is deliberately fresh:
it is not the comb and the bald man retold, not the raincoat or the
candle from the brief, and not the life-jacket-for-a-fish lines
already entered in this bounty.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same pitch on every run. The output is 93 characters
of UTF-8 text (93 bytes, plain ASCII), within the 1–199 character gate,
on a single line.
