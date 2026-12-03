"""Compare real ladder graphs to degree-preserving rewirings (double-edge swaps).
Usage: python3 null_model.py K n [trials]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sweep import ranked, build, comps
def diam(adj, nodes):
    best=0
    for s in nodes:
        d={s:0}; q=[s]
        for u in q:
            for v in adj[u]:
                if v not in d: d[v]=d[u]+1; q.append(v)
        best=max(best,d[q[-1]])
    return best
def tri(adj):
    s=[set(a) for a in adj]; t=sum(len(s[u]&s[v]) for u in range(len(adj)) for v in adj[u] if u<v)
    return t//3
def rewire(adj, rng):
    E=[(u,v) for u in range(len(adj)) for v in adj[u] if u<v]; S=set(E)
    for _ in range(10*len(E)):
        i,j=rng.randrange(len(E)),rng.randrange(len(E))
        (a,b),(c,d)=E[i],E[j]
        if rng.random()<.5: c,d=d,c
        if len({a,b,c,d})<4: continue
        e1,e2=(min(a,d),max(a,d)),(min(c,b),max(c,b))
        if e1 in S or e2 in S: continue
        S.discard(E[i]); S.discard(E[j]); S.add(e1); S.add(e2); E[i],E[j]=e1,e2
    out=[[] for _ in adj]
    for u,v in E: out[u].append(v); out[v].append(u)
    return out
K,n=int(sys.argv[1]),int(sys.argv[2]); T=int(sys.argv[3]) if len(sys.argv)>3 else 3
words=[w for w in ranked[:K] if len(w)==n]; adj,_=build(words); g=comps(adj)
print(f"real    : words={len(words)} edges={sum(map(len,adj))//2} triangles={tri(adj)} giant={len(g)} diam={diam(adj,g)}")
rng=random.Random(1)
for t in range(T):
    a=rewire(adj,rng); g2=comps(a)
    print(f"rewired : triangles={tri(a)} giant={len(g2)} diam={diam(a,g2)}",flush=True)

# --- stronger null: keep bucket sizes and each word's bucket count; shuffle memberships
def bucket_null(words, rng):
    n=len(words[0]); idx={w:i for i,w in enumerate(words)}
    import collections
    B=collections.defaultdict(list)
    for w in words:
        for i in range(n): B[(i,w[:i]+w[i+1:])].append(idx[w])
    inc=[(w,bi) for bi,b in enumerate(v for v in B.values() if len(v)>1) for w in b]
    S=set(inc)
    for _ in range(10*len(inc)):
        i,j=rng.randrange(len(inc)),rng.randrange(len(inc))
        (w1,b1),(w2,b2)=inc[i],inc[j]
        if w1==w2 or b1==b2 or (w1,b2) in S or (w2,b1) in S: continue
        S-= {inc[i],inc[j]}; inc[i],inc[j]=(w1,b2),(w2,b1); S|={inc[i],inc[j]}
    mem=collections.defaultdict(list)
    for w,b in inc: mem[b].append(w)
    adj=[set() for _ in words]
    for m in mem.values():
        for a in m: adj[a].update(m)
    for i,a in enumerate(adj): a.discard(i)
    return [list(a) for a in adj]
if len(sys.argv)>4 and sys.argv[4]=="bucket":
    for t in range(T):
        a=bucket_null(words,rng); g3=comps(a)
        print(f"bucket-shuffled: triangles={tri(a)} giant={len(g3)} diam={diam(a,g3)}",flush=True)
