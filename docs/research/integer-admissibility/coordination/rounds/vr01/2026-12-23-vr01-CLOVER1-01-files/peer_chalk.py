"""CLOVER1, VR01, run 6. Peer check of CHALK1 (local rule 1): the longest native chain w_l
and the classes of w_l - h for levels 401..700 (VEGA1/04 section 2.3; CHALK1/01 item 4).
Written from GCR1/01 section 2 and VEGA1/04 section 2.1 only; no author's program opened.
Level I = [N, 2N), N = 2^(l-1); kappa(y) = [3y+1 >= 4N]; a block maps y to (3y+1)/2^(1+kappa),
native when that division is exact. w_l = largest m such that some integer in I starts m native blocks.
h = ceil(log_3 N). Usage: python3 -I peer_chalk.py LO HI [BRUTE_MAX_L]
"""
import sys


def w_level(l: int) -> int:
    N = 1 << (l - 1)
    pieces = [(N, 2 * N - 1, 0, 0)]  # integer x in [L, H]; f^m(x) = (3^m x + b) / 2^s
    m = 0
    while True:
        p3 = 3 ** (m + 1)
        nxt = []
        for L, H, s, b in pieces:
            # kappa = 1 iff 3 f^m(x) + 1 >= 4N iff x >= ((4N-1) 2^s - 3b) / 3^(m+1)
            num = (4 * N - 1) * (1 << s) - 3 * b
            t = -((-num) // p3)  # ceiling
            for lo, hi, k in ((L, min(H, t - 1), 0), (max(L, t), H, 1)):
                if lo > hi:
                    continue
                s2, b2 = s + 1 + k, 3 * b + (1 << s)
                mod = 1 << s2
                r = (-b2 * pow(3, -(m + 1), mod)) % mod
                x = lo + ((r - lo) % mod)
                if x <= hi:
                    nxt.append((lo, hi, s2, b2))
        if not nxt:
            return m
        pieces = nxt
        m += 1


def w_brute(l: int) -> int:
    N = 1 << (l - 1)
    best = 0
    for x in range(N, 2 * N):
        y, c = x, 0
        while True:
            k = 1 if 3 * y + 1 >= 4 * N else 0
            if (3 * y + 1) % (1 << (1 + k)):
                break
            y = (3 * y + 1) >> (1 + k)
            c += 1
            if c > 4 * l:
                break
        best = max(best, c)
    return best


def h_of(l: int) -> int:
    N, h, p = 1 << (l - 1), 0, 1
    while p < N:
        p *= 3
        h += 1
    return h


def main() -> None:
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    bmax = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    if bmax:
        ok = all(w_level(l) == w_brute(l) for l in range(4, bmax + 1))
        print(f"piece method equals brute force for 4<=l<={bmax}: {ok}")
    hist: dict[int, int] = {}
    vals = []
    for l in range(lo, hi + 1):
        d = w_level(l) - h_of(l)
        vals.append(d)
        hist[d] = hist.get(d, 0) + 1
    cls = [sum(v for k, v in hist.items() if k <= -2), hist.get(-1, 0), hist.get(0, 0), hist.get(1, 0), sum(v for k, v in hist.items() if k >= 2)]
    print(f"levels {lo}..{hi}: w-h min {min(vals)} max {max(vals)} mean {sum(vals)/len(vals):.3f}; histogram {dict(sorted(hist.items()))}; classes <=-2,-1,0,1,>=2: {cls}")


if __name__ == "__main__":
    main()
