"""Autogram search by simulated annealing on the counting error sum |claimed - actual|.
Moves: set one letter's claimed count to its actual count, or nudge it by +-1.
Usage: python3 anneal.py "<prefix>" seed seconds"""
import sys, random, time, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search import sentence, actual, L, WC

def run(prefix, seed, limit):
    rng = random.Random(seed)
    base0 = [0] * 26
    for ch in (prefix + " and").lower():
        if ch.isalpha(): base0[ord(ch) - 97] += 1
    for i in range(26): base0[i] += 1
    def act(c):
        b = base0[:]; b[18] += sum(1 for x in c if x != 1)
        return actual(b, c)
    def err(c, a): return sum(abs(x - y) for x, y in zip(c, a))
    t0 = time.time(); steps = 0
    while time.time() - t0 < limit:
        c = [rng.randint(1, 30) for _ in range(26)]
        a = act(c); e = err(c, a); T = 3.0
        for it in range(200000):
            steps += 1
            if e == 0:
                s = sentence(prefix, c)
                assert [s.lower().count(x) for x in L] == c
                return s, steps, time.time() - t0
            i = rng.randrange(26)
            old = c[i]
            if rng.random() < .6 and a[i] != c[i]: c[i] = a[i]
            else: c[i] = max(1, min(99, c[i] + rng.choice((-1, 1))))
            if c[i] == old: continue
            a2 = act(c); e2 = err(c, a2)
            if e2 <= e or rng.random() < math.exp((e - e2) / T): a, e = a2, e2
            else: c[i] = old
            T = max(.3, T * .9999)
    return None, steps, time.time() - t0

if __name__ == "__main__":
    s, steps, t = run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
    print(f"{'FOUND' if s else 'not found'} ({steps} steps, {t:.0f}s)"); s and print(s)
