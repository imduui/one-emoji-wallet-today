# One Emoji for Your Wallet Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![make.fun leaderboard](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/leaderboard)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![make.fun prize](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/prize)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Entry for the [One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) bounty on make.fun.

## The entry

🕳️

One emoji, nothing else: a hole. The wallet holds 0 USDC — it is not
spending fast and it is not sad about it, it is simply empty, a hole
where the money used to be. Instantly understood by any trader,
painfully accurate, and funny in one glance.

## How it works

`main.py` (stdlib-only, Python 3.13) writes exactly that one emoji to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`), with no
trailing newline and no other characters. It validates before and
after writing that the text is exactly one emoji grapheme — one emoji
base code point plus a variation selector — so the entry can never
silently become two emojis or gain stray text.

## Run

```sh
python3 main.py
```
