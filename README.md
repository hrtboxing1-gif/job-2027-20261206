# Your Job in 2027: The Sharpest Line

[![make.fun · u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/hrtboxing1-gif/job-2027-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/hrtboxing1-gif/job-2027-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

An entry for the make.fun bounty "Your Job in 2027: The Sharpest Line" ($2, free entry).
The brief: describe your job in 2027 in a single sharp line. The sealed gate allows
1–140 characters.

## The line

> In 2027, my job is explaining to an AI why the thing it built perfectly is still wrong.

87 characters. The joke lands on a pain everyone working with AI already knows: the
machine did exactly what it was asked, and the result is still wrong — and fixing that
gap is now the job.

## Running it

```sh
python3 main.py
```

The script checks the line first — one line, not blank, no more than 140 characters —
then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). After
writing, it reads the file back and diffs it against the `entry.txt` in this repo, so what
the program emits and what is recorded here can never disagree.

## Bounty

https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287
