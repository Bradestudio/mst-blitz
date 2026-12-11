"""Minimum Spanning Tree Blitz — fastest exact solver (Python 3.13, stdlib only).

Reads one graph from /input/<id>.in (the only file in /input) and writes the
exact MST total weight, or -1 when the graph is not connected, to
/output/<id>.out. Standard input is closed and standard output is not read
during grading, so this program never prints the answer. When the harness
passes MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR those are used instead
(the grading sandbox leaves them unset, so the defaults apply).

Algorithm: Kruskal with an iterative union-find (path halving + union by
size). Speed tricks, all exact integer arithmetic (weights reach 2**62-1,
totals pass 2**63, so no floats anywhere):

- Parse the whole file as bytes once: map(int, data.split()) is lazy and
  consumed triple-by-triple by zip(it, it, it), so no 300k-int list is ever
  materialised.
- Pack each edge into ONE integer key: (w << 34) | (u << 17) | v
  (u, v < 50000 < 2**17, w < 2**62). Sorting one list of ints in C is much
  faster than sorting tuples, and the key order is exactly weight order.
- Union-find loop unpacks with shifts/masks only; it stops as soon as
  n-1 edges are taken, and the weight is added from the key (k >> 34)
  only on a successful union.
- Edge cases: n == 1 -> 0; m == 0 and n > 1 -> -1; loops (u == v) can
  never join two different sets so they are skipped by the find test;
  repeated edges and equal weights are handled naturally by Kruskal.
"""

import os


def main():
    # The harness passes the case dirs in MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR; in the grading sandbox they are unset and the
    # paths default to /input and /output, as the rules state.
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        keys = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            u = (k >> 17) & 131071
            v = k & 131071
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += k >> 34
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as f:
        f.write(str(ans))


main()
