import sys, statistics, collections
sys.path.insert(0,'/home/runner/work/Claudes-Workshop/Claudes-Workshop/ladders')
import fake_english as f, sweep
SUF=('ing','ers','ies','les','ted','ned','red','led')
def suffix_edge_share(words):
    adj,_=sweep.build(words); E=0; S=0
    for u,a in enumerate(adj):
        for v in a:
            if u<v:
                E+=1; S+= words[u][-3:]==words[v][-3:] and words[u][-3:] in SUF
    return S/E if E else 0
if __name__=='__main__':
    K,n=64435,7
    real=[w for w in sweep.ranked[:K] if len(w)==n]
    print('real', f.stats(real), f"suffix-edge share {suffix_edge_share(real):.0%}", flush=True)
    for order in (2,3):
        R=[]
        for s in range(5):
            fake=f.fake_vocab(real,order,s); st=f.stats(fake)
            R.append(st['diam']); print(f" order{order} seed{s}", st, f"real-share {len(set(fake)&set(real))/len(fake):.0%}", f"suffix-edge share {suffix_edge_share(fake):.0%}", flush=True)
        print(f" order{order} median diam {statistics.median(R)}", flush=True)
