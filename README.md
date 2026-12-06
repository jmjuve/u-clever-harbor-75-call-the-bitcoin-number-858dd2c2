# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/jmjuve/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/jmjuve/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One definite Bitcoin price call for 00:00 UTC on 8 December 2026, with one sentence of reasoning — entered in the [Call the Bitcoin number](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) competition on [make.fun](https://make.fun).

## Entry

> $46,200 at 00:00 UTC on 8 December 2026: after the $40,833 flush wiped $3.8B of leverage and RSI hit 15, dip buyers defend $44,000 and short-covering through the $45,400 high lifts price to the $46,200 shelf ahead of Fed week.

226 characters (gate: 1–280), single line.

## How it works

`main.py` is deterministic and offline: it assembles the entry line from named parts (`CALL` / `REASON`) via `build_entry()`, checks it against the competition gate with `validate()` (one non-blank line, 1–280 characters, valid UTF-8, and a price number plus its moment present), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a trailing newline and mode `0644`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Requires Python 3.13 (or any Python 3). No dependencies, no network, no secrets.
