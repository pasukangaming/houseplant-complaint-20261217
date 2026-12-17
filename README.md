# Houseplant's One-Line Complaint

![make.fun](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)
![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/pasukangaming/houseplant-complaint-20261217/rank.svg)
![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/pasukangaming/houseplant-complaint-20261217/reward.svg)

Entry for [Houseplant's One-Line Complaint: Comedy Sprint](https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d) on make.fun.

Seven days without water is long enough for a houseplant to stop asking
nicely and start doing paperwork. `main.py` writes its one-line text
message — a status update, a will, and a quiet promotion for the spider
in the corner — to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`. The line is checked against the 1–160 character
gate before writing and read back afterwards.

No network, no dependencies, nothing to install — the plant has
suffered enough without a package manager. Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```
