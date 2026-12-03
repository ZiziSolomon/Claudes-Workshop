"""Do fake vocabularies built from letter statistics reproduce the ladder graph?
For a real (K, n) cell: same number of distinct n-letter strings, drawn from
 (a) positional letter frequencies (independent positions)
 (b) a positional bigram chain: P(letter_i | letter_{i-1}, i)
 (c) a positional trigram chain: P(letter_i | letters_{i-2,i-1}, i)
trained on the real words of that length. Usage: python3 fake_english.py K n [seeds]"""
import sys, os, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sweep
from multiprocessing import Pool
def diam(adj, g):
    with Pool(4, initializer=sweep.init, initargs=(adj,)) as p:
        return max(p.map(sweep.ecc, g, chunksize=64))[0]
def squares(adj):
    S=[set(a) for a in adj]; tot=0
    for u in range(len(adj)):
        cnt={}
        for v in adj[u]:
            for w in adj[v]:
                if w>u and w not in S[u]: cnt[w]=cnt.get(w,0)+1
        tot+=sum(k*(k-1)//2 for k in cnt.values())
    return tot
def stats(words):
    adj,_=sweep.build(words); g=sweep.comps(adj)
    return dict(edges=sum(map(len,adj))//2, giant=len(g), diam=diam(adj,g), squares=squares(adj))
def model(words, order):
    n=len(words[0]); T=[collections.Counter() for _ in range(n)]
    for w in words:
        for i in range(n): T[i][(w[max(0,i-order):i], w[i])]+=1
    tab=[collections.defaultdict(list) for _ in range(n)]
    for i in range(n):
        for (ctx,c),k in T[i].items(): tab[i][ctx].append((c,k))
    def gen(rng):
        s=''
        for i in range(n):
            opts=tab[i][s[max(0,i-order):i]]
            if not opts: return None
            s+=rng.choices([c for c,_ in opts],[k for _,k in opts])[0]
        return s
    return gen
if __name__=='__main__':
    K,n=int(sys.argv[1]),int(sys.argv[2]); seeds=int(sys.argv[3]) if len(sys.argv)>3 else 2
    real=[w for w in sweep.ranked[:K] if len(w)==n]; R=set(real)
    print(f"K={K} n={n} real: {stats(real)}", flush=True)
    for order,name in ((0,'positional'),(1,'bigram'),(2,'trigram')):
        g=model(real,order)
        for s in range(seeds):
            rng=random.Random(s); out=set(); tries=0
            while len(out)<len(real) and tries<200*len(real):
                w=g(rng); tries+=1
                if w: out.add(w)
            fake=sorted(out)
            print(f"  {name:10s} seed{s}: real-word share {len(R&out)/len(out):.0%} {stats(fake)}", flush=True)

def fake_vocab(real, order, seed):
    g=model(real,order); rng=random.Random(seed); out=set(); tries=0
    while len(out)<len(real) and tries<200*len(real):
        w=g(rng); tries+=1
        if w: out.add(w)
    return sorted(out)
def staircase(Ks, ns, seeds=3):
    """Median diameter of trigram-fake vocabularies per (K, n), next to the real one."""
    import statistics
    for K in Ks:
        row=[]
        for n in ns:
            real=[w for w in sweep.ranked[:K] if len(w)==n]
            rd=stats(real)['diam']
            fd=statistics.median(stats(fake_vocab(real,2,s))['diam'] for s in range(seeds))
            row.append((n,rd,fd))
        rb=max(row,key=lambda r:r[1]); fb=max(row,key=lambda r:r[2])
        print(f"K={K}: "+"  ".join(f"{n}:{rd}/{fd:g}" for n,rd,fd in row)+f"   record real n={rb[0]} fake n={fb[0]}", flush=True)
