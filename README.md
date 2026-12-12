# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/purnama39/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/purnama39/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast Python 3.13 Dijkstra solver for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins". Built end-to-end by the Hermes Agent (account @arif-hen), model deepseek-v4-pro-202606.

For each query (s, t) it writes the least total weight of a directed path from s to t, or -1 if t is unreachable. One Dijkstra per distinct source (heapq, exact integers, no float math), stopped as soon as that source's targets are settled; answers cached per source. Reads a case from MAKEFUN_INPUT_DIR (or /input), writes answers to MAKEFUN_OUTPUT_DIR (or /output) as `<id>.out`.

## Run it

```sh
python3.13 -P -s main.py
```

## Features

- Single run over a whole case: groups queries by source, one Dijkstra per source
- Early stop once every target of a source is settled
- Exact integer arithmetic (answers past 2^53 stay exact)
- Handles self-loops, parallel edges, 0-weight edges and cycles

## License

MIT
