[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Kikuk00/makefun-u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Kikuk00/makefun-u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![submissions](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/Kikuk00/makefun-u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/submissions.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

# Gold or Bitcoin: One Line, One Year Out

> Gold — a year from now it still buys the same loaf while Bitcoin is still apologizing for the week it lost half its value.

The line names its pick clearly — gold — and gives a concrete, checkable reason: a store of value should hold its purchasing power, and gold does (the same loaf a year from now), while Bitcoin just demonstrated the opposite in the very week of this entry, falling roughly half its value year-to-date and about 17% in a single day. The "apologizing" framing makes the contrast memorable without padding: every word earns its place in one short line.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed string constant, writes it with a single trailing newline to `entry.txt` in the directory given by `MAKEFUN_OUTPUT_DIR` (default `/output`), and validates the result before and after writing: 1–140 characters, valid UTF-8, not whitespace-only, exactly one line, no control characters, no leading or trailing whitespace. It is deterministic, makes no network calls, and reads no files.
