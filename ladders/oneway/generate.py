"""Find word-ladder puzzles with exactly ONE shortest solution.
Allowed words: top ALLOW of the frequency-ranked ENABLE list. Endpoints and every word on the
solution are in the top COMMON words. Uniqueness is checked in the full allowed graph."""
import sys, os, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sweep import ranked
ALLOW, COMMON = 30000, 6000
HERE = os.path.dirname(os.path.abspath(__file__))
BLOCK = set(open(os.path.join(HERE, 'blocklist.txt')).read().split()) | set(open(os.path.join(HERE, 'names.txt')).read().split())
def neighbours(words):
    B = collections.defaultdict(list)
    for w in words:
        for i in range(len(w)): B[w[:i] + '_' + w[i+1:]].append(w)
    adj = {w: [] for w in words}
    for b in B.values():
        for a in b: adj[a].extend(x for x in b if x != a)
    return adj
def bfs_count(adj, s):
    d = {s: 0}; c = {s: 1}; q = [s]
    for u in q:
        for v in adj[u]:
            if v not in d: d[v] = d[u] + 1; c[v] = c[u]; q.append(v)
            elif d[v] == d[u] + 1: c[v] += c[u]
    return d, c
def path(adj, d, s, t):
    p = [t]
    while p[-1] != s:
        p.append(next(v for v in adj[p[-1]] if d.get(v) == d[p[-1]] - 1))
    return p[::-1]
out = {}
rng = random.Random(7)
for n in (4, 5):
    allowed = [w for w in ranked[:ALLOW] if len(w) == n and w not in BLOCK]
    common = set(w for w in ranked[:COMMON] if len(w) == n and w not in BLOCK)
    adj = neighbours(allowed)
    found = collections.defaultdict(list)
    starts = sorted(common); rng.shuffle(starts)
    for s in starts:
        d, c = bfs_count(adj, s)
        for t, k in d.items():
            if t <= s or t not in common or k < 5 or c[t] != 1: continue
            p = path(adj, d, s, t)
            if all(w in common for w in p):
                found[k].append(p)
    print(n, {k: len(v) for k, v in sorted(found.items())}, flush=True)
    out[n] = {'allowed': allowed, 'puzzles': {k: v for k, v in found.items()}}
json.dump(out, open('/tmp/wl/oneway_raw.json', 'w'))
