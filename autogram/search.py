"""Search for a self-enumerating sentence (autogram):
   '<prefix> N a's, N b's, ..., and N z's.'  where every stated count is exactly right.
Method: fixed-point iteration with random partial updates (each step, a random subset of letters
jumps to its true count), restarting when stuck. Usage: python3 search.py "<prefix>" [seed] [max_seconds]"""
import sys, random, time, string
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def num(n):
    if n < 20: return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")
L = string.ascii_lowercase

def wordcounts(n):
    c = [0]*26
    for ch in num(n): 
        if ch.isalpha(): c[ord(ch)-97] += 1
    return c
WC = [wordcounts(n) for n in range(100)]
def sentence(prefix, cnt):
    parts = [f"{num(cnt[i])} {L[i]}" + ("'s" if cnt[i] != 1 else "") for i in range(26)]
    return prefix + " " + ", ".join(parts[:-1]) + " and " + parts[-1] + "."
def actual(base, cnt):
    a = base[:]
    for i in range(26):
        w = WC[cnt[i]]
        for j in range(26): a[j] += w[j]
    return a
def main():
    prefix = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    limit = float(sys.argv[3]) if len(sys.argv) > 3 else 600
    rng = random.Random(seed)
    # fixed letters: prefix + the listed letters themselves + "s" for plurals + "and"
    base0 = [0]*26
    for ch in (prefix + " and").lower():
        if ch.isalpha(): base0[ord(ch)-97] += 1
    for i in range(26): base0[i] += 1          # the letter named in "N x's"
    t0 = time.time(); steps = 0; restarts = 0
    while time.time() - t0 < limit:
        cnt = [rng.randint(1, 30) for _ in range(26)]; restarts += 1
        for _ in range(4000):
            base = base0[:]; base[18] += sum(1 for c in cnt if c != 1)   # plural s's
            a = actual(base, cnt); steps += 1
            if a == cnt:
                s = sentence(prefix, cnt)
                # independent verification by counting the rendered sentence
                real = [s.lower().count(ch) for ch in L]
                assert real == cnt, "verification failed"
                print(f"FOUND after {steps} steps, {restarts} restarts, {time.time()-t0:.0f}s\n{s}", flush=True)
                return s
            if max(a) > 99: break
            p = rng.random() * .5 + .1
            cnt = [a[i] if (a[i] != cnt[i] and rng.random() < p) else cnt[i] for i in range(26)]
    print(f"not found: {steps} steps, {restarts} restarts")
if __name__ == "__main__": main()
