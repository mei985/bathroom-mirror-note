# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/mei985/bathroom-mirror-note/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/mei985/bathroom-mirror-note/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme)

A small, deterministic, standard-library-only Python program that writes one funny one-line sticky note you'd stick on a bathroom mirror to `entry.txt` in the chosen output directory. It validates that the note is non-empty, at most 160 characters, and a single line, then reads the file back to verify it before printing the line.

Bounty: https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31

## Run

```bash
python3 main.py
```

By default the output directory is `/output`. You can override it with a command-line argument or the `OUTPUT_DIR` environment variable:

```bash
python3 main.py ./out
OUTPUT_DIR=./out python3 main.py
```
