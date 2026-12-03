import sys, collections, json
from multiprocessing import Pool
enable=set(w.strip() for w in open('/tmp/dl/enable.txt'))
ranked=[]; seen=set()
for line in open('/tmp/dl/freq.txt'):
    w=line.split()[0]
    if w in enable and w not in seen and w.isalpha(): ranked.append(w); seen.add(w)
ADJ=None
def ecc(s):
    d=[-1]*len(ADJ); d[s]=0; q=[s]; last=s
    for u in q:
        du=d[u]+1
        for v in ADJ[u]:
            if d[v]<0: d[v]=du; q.append(v); last=v
    return d[last], s, last
def build(words):
    idx={w:i for i,w in enumerate(words)}; B=collections.defaultdict(list)
    n=len(words[0])
    for w in words:
        for i in range(n): B[(i,w[:i]+w[i+1:])].append(idx[w])
    adj=[set() for _ in words]
    for b in B.values():
        if len(b)>1:
            for a in b: adj[a].update(b)
    for i,a in enumerate(adj): a.discard(i)
    return [list(a) for a in adj], B
def comps(adj):
    lab=[-1]*len(adj); out=[]
    for s in range(len(adj)):
        if lab[s]>=0: continue
        lab[s]=len(out); q=[s]
        for u in q:
            for v in adj[u]:
                if lab[v]<0: lab[v]=lab[s]; q.append(v)
        out.append(q)
    return max(out,key=len)
def init(a):
    global ADJ; ADJ=a
if __name__=='__main__':
    Ks=[int(x) for x in sys.argv[1].split(',')]; ns=[int(x) for x in sys.argv[2].split(',')]
    print("total ranked",len(ranked),flush=True)
    res=[]
    for K in Ks:
        voc=ranked[:K]
        for n in ns:
            words=[w for w in voc if len(w)==n]
            if len(words)<10: continue
            adj,B=build(words); g=comps(adj)
            with Pool(4,initializer=init,initargs=(adj,)) as p:
                e=max(p.map(ecc,g,chunksize=64))
            D,a,b=e
            # path
            init(adj); par={a:None}; q=[a]
            for u in q:
                for v in adj[u]:
                    if v not in par: par[v]=u; q.append(v)
            path=[b]
            while par[path[-1]] is not None: path.append(par[path[-1]])
            path=[words[i] for i in reversed(path)]
            r=dict(K=K,n=n,N=len(words),giant=len(g),diam=D,path=path)
            res.append(r); print(json.dumps(r),flush=True)
    json.dump(res,open(sys.argv[3],'w'))
