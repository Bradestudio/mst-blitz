# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Bradestudio/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Bradestudio/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`
($2 total, top 1 $0.63, 10 paid places, deadline 16 Dec 2026 08:00 WIB).

## What it is

`main.py` — a single-file, stdlib-only Python 3.13 program. It reads one
graph from `/input/<id>.in` and writes the exact MST total weight (or `-1`
when disconnected) to `/output/<id>.out`.

## Algorithm

Kruskal + iterative union-find (path halving, union by size), with all
speed in the constants:

- **Fast parse:** `map(int, data.split())` consumed lazily, triple by
  triple — no intermediate 300k-int list.
- **Packed sort key:** each edge becomes one int,
  `(w << 34) | (u << 17) | v`. Sorting a flat list of ints in C beats
  sorting tuples, and key order is exactly weight order.
- **Early stop:** the loop ends as soon as `n - 1` edges are taken.
- **Exact integers only:** weights reach 2^62 - 1 and totals pass 2^63 —
  no floats anywhere, so no rounding or truncation bugs.

## Local verification (Python 3.12, this machine)

- All 7 public kit examples pass (answers 6, -1, 7, 0,
  13844065254536904701, -1, practice 16852277187083699135348).
- 11 self-generated hidden-like tests (random 50k vertices / 100k edges,
  long chain, star, dense 390 vertices / 77k edges, weights 1–3,
  disconnected-by-one-vertex, loops + repeated edges, zeros + giants,
  disconnected halves, single vertex, two vertices no edges) — all pass
  against an independent heap-Prim reference implementation.
- Timing (median of 5 runs, wall incl. interpreter start):
  worst hidden-like test ≈ 215 ms (50k vertices / 100k edges),
  practice test ≈ 111 ms. Hidden caps are 1.05–1.28 s per test.
  The reference plain Kruskal takes 230–320 ms wall on make.fun graders.

## Repo contents

Only `main.py` and this `README.md` belong in the submitted repository.
(`kit/`, `kit.tgz` and `bench/` in the working directory are local
development material, not part of the entry.)
