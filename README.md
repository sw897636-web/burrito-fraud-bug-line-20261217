# Burrito Fraud Bug Line

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun bounty
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
one bug-report subject line where the reporter is obviously the one at
fault and never notices.

> Bank froze my card over the 2 a.m. burrito I reported as fraud

`main.py` (pure standard library) writes the line to `entry.txt` in the
output directory named by `MAKEFUN_OUTPUT_DIR`, falling back to `/output`.
The `entry.txt` in this repository is a static copy of that output.
