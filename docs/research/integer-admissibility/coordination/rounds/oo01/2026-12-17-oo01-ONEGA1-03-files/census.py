"""ONEGA1/03 run B: census of root cosets K m^j0 A^4 for the multiplier m = x^2+x+1.

Usage: python3 census.py KDEG_MAX > census.txt

For each odd K of degree <= KDEG_MAX with m not dividing K, and j0 in 0..3:
build the transducer by closure (at most 64 states) and report
  - whether the whole graph has a lower potential (levels conserved but for gaining edges),
  - whether the graph without the root loop has an upper potential, and its non-tight edges,
  - whether, on the section of states with phi = phi(root), every tight return is F^j on the
    parameter (F = 1 + sigma + sigma^2), for every parameter (symbolic remainder),
  - whether two section states can reach the same section state on the same digits (a merger
    of the flag),
  - captured entries by degree 2..12, by simulation of the transducer.
"""
import sys

sys.path.insert(0, "../2026-12-16-oo01-ONEGA1-02-files")
from build_tables import build  # noqa: E402
from poly import deg, mod, mul  # noqa: E402

M = 0b111


def F(A):
    return A ^ (A >> 1) ^ (A >> 2)


def analyse(sysd):
    n = len(sysd["states"])
    cells = {}
    for key, (s2, e, B, u) in sysd["cells"].items():
        s, a = map(int, key.split(","))
        cells[(s, a)] = (s2, e, B)
    gain = {ed: 2 * cells[ed][1] - 1 for ed in cells}
    out = {"states": n}
    if cells[(0, 0)][0] != 0 or cells[(0, 0)][1:] != (1, 0):
        out["type"] = "root digit 0 is not a loop"
        return out, cells, None, None
    # lower potential on the whole graph: no cycle of negative gain
    def bf(edges, sign):
        phi = [0] * n
        for it in range(n + 1):
            ch = False
            for ed in edges:
                s2 = cells[ed][0]
                if phi[ed[0]] + sign * gain[ed] < phi[s2]:
                    phi[s2] = phi[ed[0]] + sign * gain[ed]
                    ch = True
            if not ch:
                return phi
        return None
    lower = bf(list(cells), +1)
    noloop = [ed for ed in cells if ed != (0, 0)]
    up = bf(noloop, -1)
    out["lower"] = lower is not None
    out["upper_noloop"] = up is not None
    if up is None:
        out["type"] = "gains off the loop"
        return out, cells, None, None
    phi = [-v for v in up]
    # normalise to the least solution from the root: recompute by longest path from root
    phi = {0: 0}
    for _ in range(4 * n):
        for ed in noloop:
            s2 = cells[ed][0]
            if ed[0] in phi and (s2 not in phi or phi[s2] < phi[ed[0]] + gain[ed]):
                phi[s2] = phi[ed[0]] + gain[ed]
    phi = [phi[s] for s in range(n)]
    red = {ed: gain[ed] - (phi[cells[ed][0]] - phi[ed[0]]) for ed in noloop}
    assert all(v <= 0 for v in red.values())
    drops = sorted(ed for ed in noloop if red[ed] < 0)
    out["drops"] = [(ed, red[ed]) for ed in drops]
    out["type"] = "levels conserved off the loop" if not drops else "levels with losing edges"
    sect = [s for s in range(n) if phi[s] == 0]
    out["section"] = sect
    # tight first returns to the section, symbolic: A = w + x^8 D
    Kd = 8
    isF, moves, maxblocks = True, {}, 0
    for s in sect:
        for w in range(1 << Kd):
            st, p0, p1, nb = s, w, 1 << Kd, 0
            res = None
            while res is None:
                if p1 & 1:
                    res = "undecided"
                    break
                ed = (st, p0 & 1)
                if ed == (0, 0):
                    res = "loop"
                    break
                if red[ed] < 0:
                    res = "drop"
                    break
                s2, e, B = cells[ed]
                p0, p1 = p0 >> 1, p1 >> 1
                if e:
                    p0, p1 = mul(M, p0), mul(M, p1)
                p0 ^= B
                st, nb = s2, nb + 1
                if st in sect:
                    res = "return"
            if res == "return":
                maxblocks = max(maxblocks, nb)
                j, fw, fp = nb // 2, w, 1 << Kd
                for _ in range(j):
                    fw, fp = F(fw), mul(M, fp) >> 2
                if nb % 2 or (p0, p1) != (fw, fp):
                    isF = False
                moves[(s, w)] = (st, nb)
            else:
                moves[(s, w)] = (res, nb)
    out["F"] = isF
    out["maxblocks"] = maxblocks
    # flag merger: two section states, same eight digits, same target after the same number of blocks
    merge = False
    for w in range(1 << Kd):
        tg = [moves[(s, w)] for s in sect if moves[(s, w)][0] not in ("loop", "drop", "undecided")]
        if len(tg) != len(set(tg)):
            merge = True
    out["flag_merges"] = merge
    out["undecided"] = any(v[0] == "undecided" for v in moves.values())
    return out, cells, phi, red


def captured_counts(cells, dmax=12):
    res = []
    for d in range(2, dmax + 1):
        cap = und = 0
        for C in range(1 << (d - 2), 1 << (d - 1)):
            A, s, seen, nb = mul(M, C), 0, set(), 0
            while True:
                if (s, A & 1) == (0, 0):
                    break
                if (s, A) in seen:
                    cap += 1
                    break
                if nb > 5000:
                    und += 1
                    break
                seen.add((s, A))
                s2, e, B = cells[(s, A & 1)]
                A = (mul(M, A >> 1) if e else A >> 1) ^ B
                s, nb = s2, nb + 1
        res.append(cap if not und else f"{cap}+{und}?")
    return res


def main():
    kmax = int(sys.argv[1])
    seen_tables = {}
    rows = []
    for K in range(1, 1 << (kmax + 1), 2):
        if mod(K, M) == 0:
            continue
        for j0 in range(4):
            try:
                sysd = build(f"K{K}j{j0}", M, 4, K, j0, limit=64)
            except RuntimeError:
                rows.append((K, j0, "closure exceeds 64 states"))
                continue
            sig = tuple(sorted((k, tuple(v[:3])) for k, v in sysd["cells"].items()))
            first = seen_tables.setdefault(sig, (K, j0))
            out, cells, phi, red = analyse(sysd)
            caps = captured_counts(cells) if out["type"] not in ("root digit 0 is not a loop",) else None
            rows.append((K, j0, out, caps, first))
    print("K(mask) j0 | states | type | drops | section | F on section | flag merges | captured entries, degree 2..12 | same table as")
    tally = {}
    for row in rows:
        if len(row) == 3:
            print(row[0], row[1], "|", row[2])
            tally[row[2]] = tally.get(row[2], 0) + 1
            continue
        K, j0, out, caps, first = row
        key = (out["type"], out.get("F"), out.get("flag_merges"), any(c != 0 for c in caps) if caps else None)
        tally[key] = tally.get(key, 0) + 1
        print(" ".join(str(v) for v in (K, j0, "|", out["states"], "|", out["type"], "|", out.get("drops", ""), "|", out.get("section", ""), "|",
              out.get("F", ""), "|", out.get("flag_merges", ""), "|", caps, "|", "" if first == (K, j0) else first)).rstrip())
    print()
    print("tally by (type, F on section, flag merges, some entry captured at degree <= 12):")
    for key in sorted(tally, key=str):
        print("  ", key, tally[key])
    print("distinct tables:", len(seen_tables))


if __name__ == "__main__":
    main()
