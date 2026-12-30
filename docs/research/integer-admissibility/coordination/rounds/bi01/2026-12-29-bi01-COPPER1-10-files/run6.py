# BI01 COPPER1/10 run 6: second implementation for the best interleaved seed of this wave (control, y = 1+x).
# Usage: python3 run6.py OUTPUTFILE LINEPREFIX
# Reads the K words (16 hexadecimal digits each) after "words" on the first line of OUTPUTFILE starting with LINEPREFIX.
import sys
path, prefix = sys.argv[1], sys.argv[2]
line = next(l for l in open(path) if l.startswith(prefix))
words = [int(x, 16) for x in line.split("words", 1)[1].split()]
K = len(words); q = 64 * K
assert K & (K - 1) == 0 and all(0 <= w < 1 << 64 for w in words)
G = 0
for i, w in enumerate(words):
    for n in range(64):
        if (w >> n) & 1: G |= 1 << (K * n + i)
Mq = (1 << q) - 1
P = G; W = []
for t in range(q):
    W.append(bin(P).count("1")); P = (P ^ (P << 1)) & Mq
mx = max(W); tm = W.index(mx)
print("line:", line[:60].strip(), "...")
print("K =", K, "| q =", q, "| unit:", G & 1, "| period closed:", P == G)
print("maximum over all", q, "rows:", mx, "| first at t =", tm, "= %d*K + %d" % divmod(tm, K), "| fraction %.5f" % (mx / q), "| as a reduced fraction of q:", "%d/%d" % (mx // __import__("math").gcd(mx, q), q // __import__("math").gcd(mx, q)))
print("number of rows at the maximum:", W.count(mx))
print("largest critical row (t = uK):", max(W[u * K] for u in range(64)), "| largest row off the critical times:", max(W[t] for t in range(q) if t % K))
# route 2 for the critical rows: sum of the word weights
def wordrow(w, u):
    for _ in range(u): w = (w ^ (w << 1)) & ((1 << 64) - 1)
    return bin(w).count("1")
print("critical rows agree with the sums of word weights:", all(W[u * K] == sum(wordrow(w, u) for w in words) for u in range(64)))
# route 3 for a few rows: coefficient n of (1+x)^t G is the sum of G_{n-s} over the submasks s of t
def row(t):
    subs = []; s = t
    while True:
        subs.append(s)
        if s == 0: break
        s = (s - 1) & t
    R = 0
    for s in subs: R ^= (G << s)
    return bin(R & Mq).count("1")
cands = [tm] + [t for t in (K, 3 * K + 5, q // 2 + K - 2, q - K + 1, 5) if bin(t).count("1") <= 12]
if bin(tm).count("1") > 12: cands = cands[1:]
print("submask route agrees on rows", cands, ":", all(row(t) == W[t] for t in cands))
print("seed weight:", W[0], "| common low coefficients (AND of all words, OR of all words): %016x %016x" % (__import__("functools").reduce(lambda a, b: a & b, words), __import__("functools").reduce(lambda a, b: a | b, words)))
