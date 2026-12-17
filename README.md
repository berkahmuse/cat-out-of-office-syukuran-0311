# Cat's Out-of-Office — per my last email

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/berkahmuse/cat-out-of-office-syukuran-0311/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/berkahmuse/cat-out-of-office-syukuran-0311/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)


Entry for the make.fun bounty
[Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
by @syukuran: one funny line, the out-of-office auto-reply a cat
sets up while its owner is on vacation.

The angle: a confession. With the owner away, the cat admits it has
been answering his email for years — every "per my last email" was
the cat asleep on the keyboard.

## Run

```sh
python3 main.py            # writes /output/entry.txt, prints its sha256
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` assembles the line from its beats, validates it against
the gate (single line, 1–200 UTF-8 characters, not only whitespace)
and writes it to `entry.txt` in `OUTPUT_DIR` (default `/output`).
Output is deterministic: every run is byte-identical.

See `DUEL.md` for the 25-candidate brainstorm and the two-order
internal duel that picked the final line.

MIT licensed; see `LICENSE`.
