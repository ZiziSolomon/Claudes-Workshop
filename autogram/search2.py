"""Generic autogram search: counts letters AND punctuation, verified on the rendered text.
Usage: python3 search2.py "<prefix>" [--punct] [seed] [seconds]"""
import sys, random, time, string
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from search import num
L = string.ascii_lowercase
PUNCT = [(",", "comma", "commas"), ("'", "apostrophe", "apostrophes"), ("-", "hyphen", "hyphens")]
def items(punct):
    it = [(c, c, c + "'s") for c in L]
    return it + (PUNCT if punct else [])
def render(prefix, IT, cnt):
    parts = [f"{num(k)} {sing if k == 1 else plur}" for (sym, sing, plur), k in zip(IT, cnt)]
    return f"{prefix} " + ", ".join(parts[:-1]) + " and " + parts[-1] + "."
def count(s, IT):
    low = s.lower()
    return [low.count(sym) for sym, _, _ in IT]
def search(prefix, punct, seed, limit):
    IT = items(punct); rng = random.Random(seed); t0 = time.time(); steps = 0
    while time.time() - t0 < limit:
        cnt = [rng.randint(1, 30) for _ in IT]
        for _ in range(3000):
            s = render(prefix, IT, cnt); a = count(s, IT); steps += 1
            if a == cnt: return s, steps, time.time() - t0
            if max(a) > 99: break
            p = rng.random() * .5 + .1
            cnt = [a[i] if (a[i] != cnt[i] and rng.random() < p) else cnt[i] for i in range(len(IT))]
    return None, steps, time.time() - t0
if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--punct"]; punct = "--punct" in sys.argv
    prefix = args[0]; seed = int(args[1]) if len(args) > 1 else 0; limit = float(args[2]) if len(args) > 2 else 300
    s, steps, t = search(prefix, punct, seed, limit)
    print(f"{'FOUND' if s else 'not found'} ({steps} steps, {t:.0f}s)"); s and print(s)
