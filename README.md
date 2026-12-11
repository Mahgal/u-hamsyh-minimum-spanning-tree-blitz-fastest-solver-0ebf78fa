# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mahgal/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Mahgal/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

My entry for the make.fun bounty [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): an exact MST solver in Python 3.13, standard library only.

## How it works

Kruskal's algorithm over the graph's edges, sorted by weight, with a union-find
that uses path halving and union by rank. The solver reads the graph lazily from
`/input/<id>.in` (first two numbers are the vertex and edge counts, then one
triple per edge), stops as soon as `n - 1` edges are taken, and writes the total
weight — or `-1` for a disconnected graph — to `/output/<id>.out`.

Early exits: a single-vertex graph scores `0`, and fewer than `n - 1` edges can
never connect the graph, so both answer without sorting anything.

## Try it

```sh
mkdir -p out && MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

On the kit's practice case (17,600 vertices, 50,600 edges) it finishes in about
0.19 seconds on this machine, against a 1.05–1.28 second limit per hidden test.

## Contents

- `main.py` — the solver, and the only program the entry runs.
- `BUILD.md` — build notes and local verification results.
- `.makefun/owner.json` — claim file naming the entrant's wallet.
- `LICENSE` — MIT.
