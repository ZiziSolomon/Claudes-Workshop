"""Pick a varied puzzle set (limit reuse of each ladder edge) and tally bottleneck edges."""
import json, collections, random
o = json.load(open('/tmp/wl/oneway_raw.json'))
out = {'puzzles': [], 'allowed': {}, 'bridges': {}, 'count': {}}
for n in ('4', '5'):
    P = [p for k, v in o[n]['puzzles'].items() for p in v]
    E = collections.Counter(tuple(sorted(e)) for p in P for e in zip(p, p[1:]))
    out['count'][n] = len(P)
    out['bridges'][n] = [[a, b, c] for (a, b), c in E.most_common(12)]
    used = collections.Counter(); usedw = collections.Counter(); chosen = []
    rng = random.Random(11)
    order = sorted(P, key=lambda p: (-len(p), rng.random()))
    quota = {'4': {5: 6, 6: 6, 7: 5, 8: 4, 9: 2, 10: 1}, '5': {5: 7, 6: 6, 7: 1, 8: 1, 9: 1}}[n]
    for k in sorted(quota, reverse=True):
        cands = [p for p in order if len(p) - 1 == k]
        for _ in range(quota[k]):
            best = min(cands, key=lambda p: (sum(used[tuple(sorted(e))] for e in zip(p, p[1:])) * 3
                                             + 2 * sum(usedw[w] for w in p[1:-1])
                                             + 50 * (usedw[p[0]] + usedw[p[-1]]), rng.random()), default=None)
            if best is None: break
            cands.remove(best); chosen.append(best)
            for e in zip(best, best[1:]): used[tuple(sorted(e))] += 1
            for w in best: usedw[w] += 1
    for p in chosen: print(n, len(p) - 1, ' > '.join(p))
    out['puzzles'] += chosen
    out['allowed'][n] = o[n]['allowed']
    print('bridges', out['bridges'][n][:8])
json.dump(out, open('puzzles.json', 'w'), separators=(',', ':'))
