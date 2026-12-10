"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in and writes the exact shortest-path
distance for every query to /output/<id>.out (-1 when unreachable).

Strategy: group the queries by source, run one heap Dijkstra per distinct
source, and stop that search as soon as every target asked from the source
has been settled. Distances are Python ints, so answers past 2**53 stay
exact. A per-source "touched" list resets only the nodes a search actually
reached, so many-source cases never pay for a full N-sized clear.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))

    n, m, q = nums[0], nums[1], nums[2]
    pos = 3

    # Adjacency as two parallel flat lists per node keeps the inner loop
    # free of tuple unpacking: adj_v[u] / adj_w[u] are the edge ends.
    adj_v = [[] for _ in range(n)]
    adj_w = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj_v[u].append(v)
        adj_w[u].append(w)

    answers = ["-1"] * q

    # Group query indexes by source, then by target within the source.
    by_source = {}
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[i] = "0"
        else:
            by_source.setdefault(s, {}).setdefault(t, []).append(i)

    dist = [INF] * n
    touched = []

    dist_local = dist
    for s, targets in by_source.items():
        remaining = len(targets)
        dist_local[s] = 0
        touched.append(s)
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist_local[u]:
                continue
            hit = targets.get(u)
            if hit is not None:
                text = str(d)
                for i in hit:
                    answers[i] = text
                remaining -= 1
                if remaining == 0:
                    break
            # zip over the parallel edge lists beats building (v, w)
            # tuples once per edge at parse time on these sparse graphs.
            for v, w in zip(adj_v[u], adj_w[u]):
                nd = d + w
                if nd < dist_local[v]:
                    if dist_local[v] == INF:
                        touched.append(v)
                    dist_local[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF
        touched.clear()

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    solve()
