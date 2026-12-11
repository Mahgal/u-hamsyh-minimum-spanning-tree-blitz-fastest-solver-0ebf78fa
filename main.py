import os

def solve():
    folder = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    fname = os.listdir(folder)[0]
    stream = map(int, open(folder + "/" + fname, "rb").read().split())
    n = next(stream)
    m = next(stream)
    dest = outdir + "/" + fname[:-2] + "out"
    if n == 1:
        open(dest, "w").write("0\n")
        return
    if m < n - 1:
        open(dest, "w").write("-1\n")
        return
    edges = []
    for _ in range(m):
        u = next(stream)
        v = next(stream)
        w = next(stream)
        edges.append((w, u, v))
    edges.sort()
    root = list(range(n))
    rank = [0] * n

    def find(x):
        while root[x] != x:
            root[x] = root[root[x]]
            x = root[x]
        return x

    total = 0
    used = 0
    for w, u, v in edges:
        a = find(u)
        b = find(v)
        if a != b:
            if rank[a] < rank[b]:
                a, b = b, a
            root[b] = a
            if rank[a] == rank[b]:
                rank[a] += 1
            total += w
            used += 1
            if used == n - 1:
                break
    open(dest, "w").write((str(total) if used == n - 1 else "-1") + "\n")


solve()
