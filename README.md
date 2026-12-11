# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/konzlodon74-dot/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/konzlodon74-dot/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

A lean Python 3.13 solver that reads the single test file from /input and writes the exact minimum spanning tree weight to /output, or -1 when the graph is disconnected. It parses the input as raw byte tokens, sorts edges by weight, and runs Kruskal with a path-halving union-find, stopping as soon as the tree is complete. Weights are summed as Python integers, so totals beyond 64 bits print in full.
