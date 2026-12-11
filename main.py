"""Minimum spanning tree solver: exact MST total weight, or -1 if disconnected.

Reads the single graph file in /input/<id>.in and writes the answer to
/output/<id>.out. Pure Python 3.13 standard library, no network.

Algorithm: Kruskal's algorithm. Edges are packed into single integers with
the weight in the high bits ((w << 34) | (u << 17) | v), so a plain integer
sort orders edges by weight and is faster than sorting tuples. The
union-find is iterative, with path halving and union by size, so long chains
never hit the recursion limit. Edge weights are exact Python integers
(up to 2**62 - 1), so the total is exact however large it grows.
"""

import os


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    it = iter(nums)
    n = next(it)
    m = next(it)  # the edge count; edges follow as u v w triples
    if n == 1:
        # A single vertex is connected; its spanning tree has no edges.
        ans = "0"
    elif m == 0:
        # More than one vertex and no edges: disconnected.
        ans = "-1"
    else:
        edges = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for x in edges:
            u = (x >> 17) & 0x1FFFF
            v = x & 0x1FFFF
            pu = u
            while par[pu] != pu:
                par[pu] = par[par[pu]]
                pu = par[pu]
            pv = v
            while par[pv] != pv:
                par[pv] = par[par[pv]]
                pv = par[pv]
            if pu != pv:
                if sz[pu] < sz[pv]:
                    pu, pv = pv, pu
                par[pv] = pu
                sz[pu] += sz[pv]
                total += x >> 34
                taken += 1
                if taken == need:
                    break
        ans = str(total) if taken == need else "-1"

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(ans + "\n")


main()
