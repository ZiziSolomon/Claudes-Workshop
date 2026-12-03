"""Where do squares come from? Count complete 2x2 letter grids (w with letters a/a' at position i and b/b' at j,
all four words present) by position pair (i, j), for real words vs trigram fakes.
Usage: python3 square_positions.py K n [seeds]"""
import sys, os, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sweep, fake_english as f
def grids(words):
    n = len(words[0]); out = {}
    for i, j in itertools.combinations(range(n), 2):
        frames = collections.defaultdict(set)
        for w in words: frames[w[:i] + '_' + w[i+1:j] + '_' + w[j+1:]].add((w[i], w[j]))
        tot = 0
        for pairs in frames.values():
            if len(pairs) < 4: continue
            P = list(pairs)
            for (a, b), (c, d) in itertools.combinations(P, 2):
                if a != c and b != d and (a, d) in pairs and (c, b) in pairs: tot += 1
        out[(i, j)] = tot // 2   # each grid found from both diagonals
    return out
if __name__ == '__main__':
    K, n = int(sys.argv[1]), int(sys.argv[2]); seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    real = [w for w in sweep.ranked[:K] if len(w) == n]
    R = grids(real)
    F = collections.Counter()
    for s in range(seeds): F.update(grids(f.fake_vocab(real, 2, s)))
    print(f"K={K} n={n}  real grids={sum(R.values())}  trigram fake (mean)={sum(F.values())/seeds:.0f}")
    print("pos pair  gap  real  fake  ratio")
    for (i, j) in sorted(R, key=lambda p: (p[1]-p[0], p)):
        fk = F[(i, j)] / seeds
        print(f"  {i+1},{j+1}    {j-i}   {R[(i,j)]:5d} {fk:7.1f}  {R[(i,j)]/fk if fk else float('inf'):5.1f}")
    for gap in range(1, n):
        r = sum(v for (i, j), v in R.items() if j - i == gap); fk = sum(v for (i, j), v in F.items() if j - i == gap) / seeds
        print(f"gap {gap}: real {r}  fake {fk:.0f}  ratio {r/fk if fk else float('inf'):.1f}")
