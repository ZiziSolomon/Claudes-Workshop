"""Clique-aware branching ratio R for each (vocabulary size K, word length n).
R = expected number of *new* words reachable from a word you just arrived at,
via its other wildcard buckets. Giant component expected iff R > 1."""
import sys, collections, json
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sweep import ranked
def R(words):
    if not words: return None
    n=len(words[0]); B=collections.defaultdict(list)
    for x in words:
        for i in range(n): B[(i,x[:i]+x[i+1:])].append(x)
    tot=cnt=0
    for (i,_),b in B.items():
        m=len(b)
        if m<2: continue
        for v in b:
            s=sum(len(B[(j,v[:j]+v[j+1:])])-1 for j in range(n) if j!=i)
            tot+=s*(m-1); cnt+=m-1
    return tot/cnt if cnt else 0.0
out=[]
for K in [int(x) for x in sys.argv[1].split(',')]:
    voc=ranked[:K]
    for n in range(3,11):
        out.append(dict(K=K,n=n,R=round(R([w for w in voc if len(w)==n]),3)))
        print(out[-1],flush=True)
json.dump(out,open(sys.argv[2],'w'))
