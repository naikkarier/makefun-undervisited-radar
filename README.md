# Undervisited Radar

Entry for the make.fun bounty "Undervisited Radar: Rank the Next Roblox
Breakout". Reads one snapshot of game records per input file and writes
a ranked shortlist of at most 10 game ids under 25,000 visits that are
most likely to pass 100,000 visits within 30 days.

Approach: platform drift from established games separates quiet,
normal, viral, and empty weeks. Each eligible game gets a
spike-robust log-linear growth fit over its active days, a 30-day
projection with decaying growth, and a persistence chance driven by
staying power (favorites rate and session length). New launches use a
shrunken growth prior. Picks are ranked by breakout probability and
the list length maximizes the expected score, so empty weeks produce
an empty list.

Run: `python3 main.py` (Python 3.13, standard library only). Inputs
come from `MAKEFUN_INPUT_DIR` (default `/input`); answers go to
`MAKEFUN_OUTPUT_DIR` (default `/output`) as `<id>.out` files holding
`{"ranked": [...]}`.
