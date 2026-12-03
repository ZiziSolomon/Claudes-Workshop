"""Where is the coastline in other languages? Uses hermitdave/FrequencyWords 2018 *_50k.txt lists.
Usage: python3 languages.py DIR out.json lang1,lang2,..."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import sweep  # reuses build / comps / ecc (sweep loads its own English lists at import)
def vocab(l, D):
    seen, out = set(), []
    for line in open(os.path.join(D, l + '.txt'), encoding='utf-8'):
        w = line.split()[0].lower()
        if w.isalpha() and w not in seen: seen.add(w); out.append(w)
    return out

if __name__ == '__main__':
    D, OUT, LANGS = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
    Ks = [5000, 10000, 20000, 40000]
    res = []
    for l in LANGS:
        V = vocab(l, D)
        for K in Ks:
            voc = V[:K]; best = None; row = {}
            for n in range(3, 13):
                words = [w for w in voc if len(w) == n]
                if len(words) < 20: continue
                adj, _ = sweep.build(words); g = sweep.comps(adj)
                with Pool(4, initializer=sweep.init, initargs=(adj,)) as p:
                    Dm, a, b = max(p.map(sweep.ecc, g, chunksize=64))
                row[n] = (Dm, len(g), len(words))
                if best is None or Dm > best[1]: best = (n, Dm, words[a], words[b], len(g), len(words))
            meanlen = sum(map(len, voc)) / len(voc)
            r = dict(lang=l, K=K, meanlen=round(meanlen, 2), best_n=best[0], diam=best[1],
                     ends=[best[2], best[3]], giant=best[4], N=best[5],
                     by_n={n: v[0] for n, v in row.items()})
            res.append(r); print(json.dumps(r, ensure_ascii=False), flush=True)
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=0)
