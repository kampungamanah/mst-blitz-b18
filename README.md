# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kampungamanah/mst-blitz-b18/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/kampungamanah/mst-blitz-b18/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A speed entry for the [bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa):
exact minimum-spanning-tree weight for up to 50,000 vertices and 100,000
edges with weights below 2^62, or `-1` when the graph is disconnected.

## How it runs

The grader places one graph at `/input/<id>.in`; `main.py` (Python 3.13,
standard library only) writes the single integer answer to
`/output/<id>.out`. For local checks it also accepts explicit input and
output paths as arguments: `python3 main.py in.txt out.txt`.

## Why it is fast

- The header is parsed first, so a lone vertex or too few edges to span
  the graph answer immediately without touching the edge list.
- Otherwise one C-level `map(int, data.split())` converts every token,
  and strided slices split the flat list into parallel weight and
  endpoint columns — no per-edge tuple is ever built.
- Edge indices are sorted by weight through `ws.__getitem__`, keeping
  key extraction and comparisons in C; this beat tuple sorting, byte
  weights, and heap-based Prim in local benchmarks on practice-shaped,
  dense, chain, and many-equal-weights graphs.
- Kruskal's union-find uses union by size with path halving, plus a
  same-immediate-parent fast reject that skips most cycle edges (and
  loops) without walking either find path. The scan stops the moment
  the tree is complete.
- Weights and the total stay exact Python integers throughout, so sums
  past 2^63 print in full.

Verified against all seven public examples (including the 17,600-vertex
practice case) and 3,000 small random graphs checked against brute-force
enumeration, covering loops, repeated edges, zero and near-2^62 weights,
and disconnected inputs.

## License

MIT — see `LICENSE`.
