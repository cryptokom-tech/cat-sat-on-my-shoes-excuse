# The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes

[![make.fun · u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/cryptokom-tech/cat-sat-on-my-shoes-excuse/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/cryptokom-tech/cat-sat-on-my-shoes-excuse/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)

A [make.fun](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb) entry: a program that writes the funniest one-line excuse for being late because your cat sat on your shoes and refused to move.

## The excuse

> Sorry I'm late — my cat sat on my shoes, got warm, and stared me down until I apologised; the 9am meeting never stood a chance.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line — 127 characters, one line, UTF-8 — to `/output/entry.txt`, after checking it against the competition gate (1–159 characters, not only whitespace).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-shoes-out python3 -P -s main.py
cat /tmp/cat-shoes-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
