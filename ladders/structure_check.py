"""Real vs bucket-shuffled graph: degree assortativity and squares (4-cycles without chords).
Usage: python3 structure_check.py K n"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
K,n=int(sys.argv[1]),int(sys.argv[2])
sys.argv=[sys.argv[0],str(K),str(n),"0"]
import null_model as nm
def assort(adj):
    xs=[(len(adj[u]),len(adj[v])) for u in range(len(adj)) for v in adj[u]]
    m=len(xs); mx=sum(a for a,_ in xs)/m
    cov=sum((a-mx)*(b-mx) for a,b in xs)/m; var=sum((a-mx)**2 for a,_ in xs)/m
    return cov/var
def squares(adj):
    S=[set(a) for a in adj]; c=0
    for u in range(len(adj)):
        for v in adj[u]:
            for w in adj[v]:
                if w<=u or w in S[u]: continue
                # u,w non-adjacent, two-step; count common nbrs pairs
                pass
    # count pairs (u,w) non-adjacent with >=2 common neighbours -> induced squares
    tot=0
    for u in range(len(adj)):
        cnt={}
        for v in adj[u]:
            for w in adj[v]:
                if w>u and w not in S[u]: cnt[w]=cnt.get(w,0)+1
        tot+=sum(k*(k-1)//2 for k in cnt.values())
    return tot
words=nm.words; adj=nm.adj
rng=random.Random(2); b=nm.bucket_null(words,rng)
for name,a in (("real",adj),("bucket-shuffled",b)):
    print(f"{name:16s} assortativity={assort(a):+.3f} squares={squares(a)}")
