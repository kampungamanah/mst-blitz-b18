import gc
import os
import sys

gc.disable()


def solve(data):
    # Header first: trivial cases never pay for parsing the edge list.
    head, _, _ = data.partition(b"\n")
    n, m = map(int, head.split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # One C-level pass turns every token into an int; strided slices then
    # split the flat list into parallel weight / endpoint columns.
    nums = list(map(int, data.split()))
    ws = nums[4::3]
    us = nums[2::3]
    vs = nums[3::3]
    del nums
    # Sort edge indices by weight only. Key extraction and comparisons
    # stay in C, and no per-edge tuple is ever built; equal weights keep
    # file order, which Kruskal is indifferent to.
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        # Same immediate parent => same component (loops included):
        # reject without walking either find path.
        if parent[u] == parent[v]:
            continue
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
            total += ws[i]
            need -= 1
            if not need:
                return total
    return -1


def main():
    if len(sys.argv) > 2:
        src, dst = sys.argv[1], sys.argv[2]
    else:
        name = os.listdir("/input")[0]
        src = "/input/" + name
        dst = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(src, "rb") as f:
        data = f.read()
    ans = solve(data)
    with open(dst, "w") as f:
        f.write(str(ans) + "\n")


main()
