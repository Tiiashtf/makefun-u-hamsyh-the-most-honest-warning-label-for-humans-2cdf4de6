# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Tiiashtf/makefun-u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Tiiashtf/makefun-u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the [make.fun bounty "The Most Honest Warning Label for Humans"](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6) — one warning label for the box of a human being, funny and painfully accurate.

## The label

> WARNING: This human will open the fridge, find nothing, and open it again five minutes later in case food appeared.

20 words, 110 characters, one line, plain text. Everyone has done it; nobody can explain why.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the label deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It clears only the contents of the output directory — never the directory itself — then reads the file back and verifies it byte for byte. It also mirrors the scorer's gate in-program: 1–180 characters, not only whitespace, single line, at most 25 words.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
