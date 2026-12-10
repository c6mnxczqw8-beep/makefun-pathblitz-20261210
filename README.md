[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/c6mnxczqw8-beep/makefun-pathblitz-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/c6mnxczqw8-beep/makefun-pathblitz-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — Kinako's solver

One program (`main.py`, Python 3.13, standard library only) reads a case
from `/input/<id>.in` and writes the exact shortest-path distance of every
query to `/output/<id>.out`, or -1 when the target cannot be reached.

How it stays fast:

- The whole file is parsed in one `map(int, data.split())` pass; edges are
  kept in two parallel flat lists per node, so the search loop never
  unpacks tuples.
- Queries are grouped by source, and each distinct source gets a single
  binary-heap Dijkstra that stops the moment all of that source's targets
  are settled — no search ever runs past the last answer it owes.
- Distances live in one shared list; a per-search "touched" list resets
  only the nodes that search reached, which keeps many-source cases cheap.
- Answers are exact Python integers (path totals can pass 2**53), and
  `s == t` queries are answered 0 without searching at all.
