"""Levels a..b of 3x+1 with level.py; prints l, w-h per level and the class table by blocks of 200. CHALK1, VR01."""
import sys
from math import log
from multiprocessing import Pool
from level import job, report

if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    with Pool(2) as pool:
        everything = []
        for lo in range(a, b + 1, 200):
            r = pool.map(job, [(l, 3, 1, False) for l in range(lo, min(lo + 199, b) + 1)], chunksize=1)
            everything += r
            report(f"3x+1 {lo}-{min(lo+199,b)}", r, 3)
    report(f"3x+1 {a}-{b}", everything, 3)
    print("outside", [l for l, h, w, *_ in everything if not h - 3 - log(log(l)) / log(3) <= w <= h + 2 + 2 * log(l) / log(3)])
    print("w-h", " ".join(str(w - h) for _, h, w, *_ in everything))
