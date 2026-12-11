# Build notes — Minimum Spanning Tree Blitz

- Official API rechecked 2026-12-11: free entry (entryFeesUsd 0.00), status open.
- Kit RULES.txt / competition.yaml read in full: main.py, Python 3.13, standard
  library only, reads `/input/<id>.in`, writes `/output/<id>.out`.
- Method: Kruskal over weight-sorted edges with a path-halving, union-by-rank
  disjoint set; lazy integer stream so no giant table is built; early exits for
  a single vertex and for fewer than n - 1 edges; stops at n - 1 taken edges.
- Local verification (2026-12-11, this session): all 7 kit examples byte-match
  their references — ex1-brief, ex2-brief, ex3-brief, ex4-one-vertex,
  ex5-edges (answer above 2^63), ex6-no-edges, p1-practice. Two runs of
  p1-practice produce byte-identical output. Practice case wall time ~0.19 s
  against a 1.05–1.28 s per-test limit.
- README carries the three make.fun badges for Mahgal/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.
