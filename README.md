# The Funniest Lazy One-Liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/kiko719/lazy-delegation-loop/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/kiko719/lazy-delegation-loop/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun bounty
[u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
— "The Funniest Lazy One-Liner".

## The line (100 characters, exactly one line)

> I delegated today's work to tomorrow, but tomorrow delegated it straight back to me — with interest.

The joke is a delegation loop: the laziest move of all is handing
today's work to tomorrow, and tomorrow hands it straight back — with
interest, so the work comes back bigger than it left. Specific,
unexpected, and sayable in one breath.

## Build

```sh
python3 main.py   # prints the line, writes entry.txt and answer.txt to the output dir, exit 0
```

The program reads `MAKEFUN_OUTPUT_DIR` (or `/output` when unset) and
writes the line there. Deterministic: repeated runs produce identical
bytes. No third-party packages needed — the program uses only the
Python standard library and runs in the grader's `python:3.13-slim`
container as-is.
