"""Running maxima of v2 over G4 boxes from g4.c histograms (VR01 CRANE1).

Usage: python3 analyze_g4.py BRUTE_FILE BRUTE_CAP FAMILY_FILE [MATCH_FILE MATCH_T] CAPS...
Histogram lines "H h v count"; brute rows are used for h <= BRUTE_CAP, match rows above it.
Family lines "F h j i e d v ok"; e == 1 is a cube.
"""

import math
import sys
from collections import defaultdict


def read_hist(path: str, hmin: int, hmax: int) -> dict[int, dict[int, int]]:
    hist: dict[int, dict[int, int]] = defaultdict(dict)
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("H "):
                continue
            _, h, v, c = line.split()
            h_i = int(h)
            if hmin <= h_i <= hmax:
                hist[h_i][int(v)] = int(c)
    return hist


def read_family(path: str) -> dict[int, list[tuple[int, int, int, int]]]:
    fam: dict[int, list[tuple[int, int, int, int]]] = defaultdict(list)
    with open(path, encoding="utf-8") as f:
        for line in f:
            _, h, j, i, e, d, v, _ok = line.split()
            fam[int(h)].append((int(j), int(i), int(e), int(v)))
    return fam


def main() -> None:
    args = sys.argv[1:]
    brute, bcap, famfile = args[0], int(args[1]), args[2]
    rest = args[3:]
    match_t = None
    if rest and not rest[0].isdigit():
        match, match_t = rest[0], int(rest[1])
        rest = rest[2:]
    caps = [int(x) for x in rest]
    hist = read_hist(brute, 3, bcap)
    top = bcap
    if match_t is not None:
        hist.update(read_hist(match, bcap + 1, 10**9))
        top = max(hist)
    fam = read_family(famfile)
    best, ties, best_nc, ties_nc = -1, 0, -1, 0
    records = []
    v4_fail = []
    out = {}
    for h in range(3, top + 1):
        row = dict(hist.get(h, {}))
        cubes = [v for (_j, _i, e, v) in fam.get(h, []) if e == 1]
        row_nc = dict(row)
        for v in cubes:
            row_nc[v] = row_nc.get(v, 0) - 1
            if row_nc[v] == 0:
                del row_nc[v]
        if row:
            m = max(row)
            if m > best:
                records.append((h, m, m in cubes and row[m] == cubes.count(m), m in cubes))
                best, ties = m, 0
            if m == best:
                ties += row[m]
        if row_nc:
            m = max(row_nc)
            if m > best_nc:
                best_nc, ties_nc = m, 0
            if m == best_nc:
                ties_nc += row_nc[m]
        valid = match_t is None or h <= bcap or best_nc >= match_t
        if not valid:
            raise SystemExit(f"cap {h}: maximum below matching threshold")
        bound = math.ceil(4 * math.log2(h)) + 1
        if best > bound:
            v4_fail.append((h, best, bound))
        out[h] = (best, ties, best_nc, ties_nc)
    print("cap  max ties  max_without_cubes ties")
    for c in caps:
        print(c, *out[c])
    print("record onsets (cap, new max, only cubes attain it, a cube attains it):")
    print(records)
    print("V4 failures:", v4_fail if v4_fail else "none", "for caps 3 ..", top)


if __name__ == "__main__":
    main()
