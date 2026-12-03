"""Run the letter-only search repeatedly and collect DISTINCT autograms, to estimate how many exist.
Usage: python3 collect.py "<prefix>" seed seconds out.txt"""
import sys, random, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search import sentence, actual, L

prefix, seed, limit, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
rng = random.Random(seed)
base0 = [0] * 26
for ch in (prefix + " and").lower():
    if ch.isalpha(): base0[ord(ch) - 97] += 1
for i in range(26): base0[i] += 1
found = {}; t0 = time.time(); restarts = 0
while time.time() - t0 < limit:
    cnt = [rng.randint(1, 30) for _ in range(26)]; restarts += 1
    for _ in range(4000):
        base = base0[:]; base[18] += sum(1 for c in cnt if c != 1)
        a = actual(base, cnt)
        if a == cnt:
            s = sentence(prefix, cnt)
            assert [s.lower().count(c) for c in L] == cnt
            found[tuple(cnt)] = found.get(tuple(cnt), 0) + 1
            break
        if max(a) > 99: break
        p = rng.random() * .5 + .1
        cnt = [a[i] if (a[i] != cnt[i] and rng.random() < p) else cnt[i] for i in range(26)]
with open(out, 'w') as f:
    for k, v in found.items(): f.write(f"{v}\t{sentence(prefix, list(k))}\n")
print(seed, "distinct", len(found), "hits", sum(found.values()), "restarts", restarts)
