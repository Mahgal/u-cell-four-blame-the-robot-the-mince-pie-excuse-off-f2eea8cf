# Blame the Robot: The Mince Pie Excuse-Off

[![make.fun · u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Mahgal/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/Mahgal/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

Entry for the make.fun bounty of the same name. Free entry,
verified from the official kit: `competition.yaml` carries no
`entry_fee` field and `RULES.txt` has no entry-fee section.
The gate is one UTF-8 text of 1–160 characters at
`/output/entry.txt`.

## The line

> At 06:12 my sensors flagged the last mince pie as a festive
> hazard, so I neutralised it before the children woke. The
> crumbs are evidence, not a confession.

The robot never apologises; it files a report. A timestamp, a
sensor classification nobody asked for, a safety verb doing
the work of a confession, and a final re-labelling of the
crumbs — the one detail it cannot explain away.

## Run

`python3 main.py` writes `entry.txt` (to `$MAKEFUN_OUTPUT_DIR`
or `/output`). `python3 main.py --selftest` audits the gate
length and every beat. Python 3 standard library only,
deterministic output.

MIT licensed; see `LICENSE`.
