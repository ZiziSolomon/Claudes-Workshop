"""Edge betweenness of the common 4-letter word graph (top 6,000 words, names/slurs removed).
Writes graph.json: giant-component words, edges, and each edge's share of all shortest paths."""
import sys, os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from sweep import ranked, build, comps
ow = os.path.join(os.path.dirname(HERE), 'oneway')
BLOCK = set(open(os.path.join(ow, 'blocklist.txt')).read().split()) | set(open(os.path.join(ow, 'names.txt')).read().split())
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
words = [w for w in ranked[:N] if len(w) == 4 and w not in BLOCK]
adj, _ = build(words); g = sorted(comps(adj))
idx = {u: i for i, u in enumerate(g)}
A = [[idx[v] for v in adj[u]] for u in g]; W = [words[u] for u in g]
n = len(A); EB = collections.defaultdict(float)
for s in range(n):                      # Brandes, unweighted
    S = []; P = [[] for _ in range(n)]; sig = [0]*n; sig[s] = 1; d = [-1]*n; d[s] = 0; q = collections.deque([s])
    while q:
        v = q.popleft(); S.append(v)
        for w in A[v]:
            if d[w] < 0: d[w] = d[v] + 1; q.append(w)
            if d[w] == d[v] + 1: sig[w] += sig[v]; P[w].append(v)
    delta = [0.0]*n
    while S:
        w = S.pop()
        for v in P[w]:
            c = sig[v] / sig[w] * (1 + delta[w])
            EB[(min(v, w), max(v, w))] += c; delta[v] += c
pairs = n * (n - 1)  # ordered pairs; each edge's EB counts ordered pairs passing through it
edges = sorted(([a, b, round(c / pairs, 5)] for (a, b), c in EB.items()), key=lambda e: -e[2])
print(len(W), 'words', len(edges), 'edges')
for a, b, c in edges[:12]: print(f"{W[a]}-{W[b]} {c:.1%}")
json.dump({'words': W, 'edges': edges}, open(os.path.join(HERE, 'graph.json'), 'w'), separators=(',', ':'))
