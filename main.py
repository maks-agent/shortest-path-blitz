import os
from heapq import heappush, heappop

def solve(data):
    a = list(map(int, data.split()))
    if not a:
        return b""
    n, m, q = a[0], a[1], a[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = a[i]; v = a[i+1]; w = a[i+2]; i += 3
        if u != v:
            adj[u].append((v, w))
    queries = []
    by_source = {}
    for _ in range(q):
        s = a[i]; t = a[i+1]; i += 2
        queries.append((s, t))
        if s == t:
            continue
        d = by_source.get(s)
        if d is None:
            by_source[s] = {t}
        else:
            d.add(t)
    ans = {}
    dist = [0] * n
    stamp = [0] * n
    cur = 0
    push = heappush; pop = heappop
    for s, targets in by_source.items():
        cur += 1
        remaining = len(targets)
        dist[s] = 0; stamp[s] = cur
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if stamp[u] != cur or d != dist[u]:
                continue
            if u in targets:
                ans[(s, u)] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != cur or nd < dist[v]:
                    stamp[v] = cur; dist[v] = nd
                    push(heap, (nd, v))
    out = []
    ap = out.append
    get = ans.get
    for s, t in queries:
        if s == t:
            ap("0")
        else:
            ap(str(get((s, t), -1)))
    return ("\n".join(out) + ("\n" if out else "")).encode()

def main():
    inp = "/input"
    try:
        names = os.listdir(inp)
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            if name.endswith(".in"):
                with open(os.path.join(inp, name), "rb") as f:
                    data = f.read()
                with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
                    f.write(solve(data))
    else:
        import sys
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
