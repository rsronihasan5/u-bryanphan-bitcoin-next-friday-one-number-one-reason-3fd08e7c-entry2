# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rsronihasan5/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c-entry2/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rsronihasan5/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c-entry2/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty
[u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c):
one line holding a single exact Bitcoin USD price for Friday 18 Dec 2026
and the one concrete reason behind it.

## The line

> Bitcoin closes Friday 18 Dec at $48,910: it rose Dec 12 despite Dec 11's 197.2m ETF outflow, so spot demand is absorbing fund selling, not following it.

152 characters, exactly one dollar figure. The reasoning and the eleven
rejected candidates are in [CANDIDATES.md](CANDIDATES.md).

## Run

```sh
python3 -P -s main.py
```

Standard library only. The program validates the line against the gate
(1-160 characters, single line, exactly one dollar figure), clears only
the contents of `/output` (symlink-safe, never removing `/output`
itself), writes `/output/entry.txt` atomically with no trailing newline,
and verifies the written bytes by reading them back.

## License

MIT, see [LICENSE](LICENSE).
