import os, sys
from heapq import heappush, heappop

indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(indir)[0]
with open(os.path.join(indir, name), "rb") as f:
    data = f.read()
toks = data.split()
pos = 0
n = int(toks[0]); m = int(toks[1]); q = int(toks[2])
pos = 3
adj = [[] for _ in range(n)]
end = pos + 3 * m
i = pos
while i < end:
    u = int(toks[i]); v = int(toks[i + 1]); w = int(toks[i + 2])
    adj[u].append((v, w))
    i += 3
pos = end
out = [None] * q
paircache = {}
by_src = {}
for k in range(q):
    s = int(toks[pos]); t = int(toks[pos + 1]); pos += 2
    out[k] = 0 if s == t else None
    if s != t:
        lst = by_src.get(s)
        if lst is None:
            lst = by_src[s] = []
        lst.append((k, t))

INF = float("inf")

def solve(src):
    if src in paircache:
        return
    dist = {}
    dist[src] = 0
    heap = [(0, src)]
    targets = [t for (_, t) in by_src.get(src, ())]
    remaining = set()
    for t in targets:
        if t not in remaining and t != src:
            remaining.add(t)
    while heap and remaining:
        d, u = heappop(heap)
        if d > dist.get(u, INF):
            continue
        if u in remaining:
            remaining.discard(u)
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                heappush(heap, (nd, v))
    paircache[src] = dist

for s, qlist in by_src.items():
    solve(s)
    dist = paircache[s]
    for k, t in qlist:
        d = dist.get(t)
        out[k] = -1 if d is None else d

res = b"\n".join(str(x).encode() for x in out)
outname = name[:-3] if name.endswith(".in") else name
with open(os.path.join(outdir, outname + ".out"), "wb") as f:
    f.write(res + b"\n")
