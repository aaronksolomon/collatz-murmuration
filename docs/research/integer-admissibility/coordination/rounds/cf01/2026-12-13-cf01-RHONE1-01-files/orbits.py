"""Runs B, C: follow T_m (m = x^2+x+1 over F_2) from every nonzero polynomial
of degree <= DMAX until the orbit closes or a step cap is reached.

usage: orbits.py DMAX STEPCAP [SECONDS]
Polynomials are ints used as bit vectors (bit i = coefficient of x^i).
"""
import sys
import time


def step(f: int) -> int:
    return (f ^ (f << 1) ^ (f << 2) ^ 1) >> 1 if f & 1 else f >> 1


def v2(u: int) -> int:
    return (u & -u).bit_length() - 1


def find_cycle(f: int, cap: int) -> int | None:
    """Brent: return a point on the cycle reached from f, or None at the cap."""
    power = lam = 1
    tortoise, hare = f, step(f)
    steps = 1
    while tortoise != hare:
        if power == lam:
            tortoise = hare
            power *= 2
            lam = 0
        hare = step(hare)
        lam += 1
        steps += 1
        if steps > cap:
            return None
    return hare


def describe(p: int) -> tuple[int, int, int, int, int, int]:
    """(least element as int, u, n, min degree, visits to min degree, max degree)."""
    pts = []
    f = p
    while True:
        pts.append(f)
        f = step(f)
        if f == p:
            break
    u = sum(q & 1 for q in pts)
    dmin = min(q.bit_length() for q in pts) - 1
    visits = sum(1 for q in pts if q.bit_length() - 1 == dmin)
    least = min(q for q in pts if q.bit_length() - 1 == dmin)
    return least, u, len(pts), dmin, visits, max(q.bit_length() for q in pts) - 1


def main() -> None:
    dmax, cap = int(sys.argv[1]), int(sys.argv[2])
    budget = float(sys.argv[3]) if len(sys.argv) > 3 else 1e18
    t0 = time.time()
    small = 1 << (dmax + 1)
    label: dict[int, int] = {}  # small state -> least element of its cycle (0 = unresolved)
    cycles: dict[int, tuple[int, int, int, int, int, int]] = {}
    members: dict[int, set[int]] = {}
    unresolved = []
    longest = 0
    for start in range(1, small):
        if time.time() - t0 > budget:
            print("GLOBAL STOP at start", start)
            unresolved.extend(range(start, small))
            break
        if start in label:
            continue
        # walk until a labelled small state or a repeated small state
        path = []
        seen = set()
        f = start
        steps = 0
        found = None
        p = None
        while steps <= min(cap, 20000):
            if f < small:
                if f in label and label[f]:
                    found = label[f]
                    break
                if f in seen:
                    p = f
                    break
                seen.add(f)
                path.append(f)
            f = step(f)
            steps += 1
        if found is None:
            if p is None:
                p = find_cycle(f, cap)
            if p is None:
                unresolved.append(start)
                for q in path:
                    label[q] = 0
                continue
            d = describe(p)
            found = d[0]
            if found not in cycles:
                cycles[found] = d
                g = p
                mem = set()
                while True:
                    if g < small:
                        mem.add(g)
                    g = step(g)
                    if g == p:
                        break
                members[found] = mem
        longest = max(longest, steps)
        for q in path:
            label[q] = found
    print(f"starts: {small - 1}; unresolved: {len(unresolved)}; seconds: {time.time() - t0:.1f}")
    if unresolved:
        print("unresolved starts (first 40):", unresolved[:40])
    rows: dict[int, list] = {}
    bad = 0
    for least, (lst, u, n, dmin, visits, dtop) in sorted(cycles.items(), key=lambda kv: (kv[1][1], kv[0])):
        k = v2(u)
        ok = dmin <= (1 << k) - 2
        bad += not ok
        rows.setdefault(u, []).append((least, n, dmin, visits, dtop, ok))
    print("cycles reached:", len(cycles), "; violations of deg f_min <= 2^k - 2:", bad)
    print("u : cycles | n==2u | min-degree histogram {dmin: count} | bound 2^k-2 | equality iff odd visits")
    for u in sorted(rows):
        k = v2(u)
        hist: dict[int, int] = {}
        eq_ok = True
        for least, n, dmin, visits, dtop, ok in rows[u]:
            hist[dmin] = hist.get(dmin, 0) + 1
        print(f"{u:6d} : {len(rows[u]):6d} | {all(r[1] == 2 * u for r in rows[u])} | {dict(sorted(hist.items()))} | {(1 << k) - 2}")
    # periodic starts within the degree window
    per = sum(len(s) for s in members.values())
    print("periodic polynomials of degree <=", dmax, ":", per)
    if dmax <= 6:
        for least, d in sorted(cycles.items(), key=lambda kv: (kv[1][1], kv[0])):
            print("cycle least=", bin(least), "u,n,dmin,visits,dmax=", d[1:], "small members:", sorted(members[least]))


main()
