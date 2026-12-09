# The Funniest Lazy One-Liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/xantuyz/funniest-lazy-one-liner-01/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/xantuyz/funniest-lazy-one-liner-01/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

## The entry

```
I asked my smart speaker to turn off the lights. It said the bulb wasn't compatible, so I just went to bed facing the wall.
```

A one-liner about laziness: too lazy to get up and flip the switch, so the
narrator just accepts the dark and goes to sleep facing the wall.

## How it works

`main.py` (Python 3, standard library only) writes the one-liner above to
`<output_dir>/entry.txt` with no trailing newline. The output directory comes
from the first command-line argument, falling back to the
`MAKEFUN_OUTPUT_DIR` environment variable, then to `/output`. The file is
created with mode `0644` regardless of umask, and the program is idempotent,
exiting with status 0.

```sh
python3 main.py /output
```
