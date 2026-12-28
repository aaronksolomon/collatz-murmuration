import os, sys, time
from multiprocessing import Pool
from census import *

T0 = time.time()
WORDS = list(primitive_words(2, 5))


def work(h):
    if time.time() - T0 > 1620:
        return pstr(h), "NOT REACHED", ""
    t = time.time()
    S = x_system(h, 2)
    lc = least_counts(S, 13)
    least = [u[0] for u in lc]
    if is_clock((0, 1), h, 2):
        return pstr(h), "clock", f"least k=7..13 {least[7:]}"
    res = power_certificate(S, 6, 5, max_rows=3000)
    cls, info = None, ""
    if res is not None and res[1] > 0:
        cls, info = "power", f"cert 6/5 rows {len(res[0])} const {res[1]}"
    else:
        sl = find_slow(S)
        if sl is not None:
            cls, info = f"slow-{sl[0]}", f"family {sl}"
        else:
            res = power_certificate(S, 9, 8, max_rows=3000)
            if res is not None and res[1] > 0:
                cls, info = "power", f"cert 9/8 rows {len(res[0])} const {res[1]}"
            else:
                cls = "undecided"
    fr = growth_rate(S, 1, (0,), iters=200)
    best = min((growth_rate(S, 1, w, iters=200), "".join(map(str, w))) for w in WORDS)
    return pstr(h), cls, f"least k=7..13 {least[7:]} | {info} | frob {fr:.5f} | best word {best[1]} {best[0]:.5f} | {time.time()-t:.1f}s"


if __name__ == "__main__":
    tally = {}
    with Pool(2) as pool:
        for name, cls, info in pool.imap(work, list(monics(2, 10)), chunksize=4):
            tally[cls] = tally.get(cls, 0) + 1
            print(name, "|", cls, "|", info)
            sys.stdout.flush()
    print("degree 10 tally", tally)
    print(f"wall {time.time() - T0:.1f}s")
