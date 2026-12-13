# boss-unsent-bot2

![Bounty](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg) ![Rank](https://make.fun/badge/gunnnntn/boss-unsent-bot2/rank.svg) ![Reward](https://make.fun/badge/gunnnntn/boss-unsent-bot2/reward.svg)

Entry for the make.fun bounty "One Line to Your Boss You'd Never Send":
https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70

`main.py` (Python standard library only) writes one line to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

See `strategy.md` for the candidate brainstorm and selection reasoning.
