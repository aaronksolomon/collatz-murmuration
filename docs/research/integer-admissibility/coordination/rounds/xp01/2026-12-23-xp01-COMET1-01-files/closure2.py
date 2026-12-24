"""XP-C2' over F_q: closure of the seeds of COMET1/01 Section 10, compared with the classes in runs 1-4 and 6."""
import re
from census import monics, is_additive_plus_const, is_clock, ppow, pmul, padd, pstr


def compose(A, B, q):
    r = ()
    for c in reversed(A):
        r = padd(pmul(r, B, q), (c,) if c else (), q)
    return r


def closure(q, maxD):
    S = set()
    for D in range(2, maxD + 1):
        for h in monics(q, D):
            if is_additive_plus_const(h, q) and not is_clock((0, 1), h, q):
                S.add(h)
    r = 1
    while q ** r <= maxD:
        D = q ** r
        for b in range(q):
            for b2 in range(q):
                if b != b2:
                    S.add(pmul(((-b) % q, 1), ppow(((-b2) % q, 1), D - 1, q), q))
        r += 1
    additive = [h for D in range(2, maxD + 1) for h in monics(q, D) if is_additive_plus_const(h, q) and h[0] == 0]
    changed = True
    while changed:
        changed = False
        for u in list(S):
            du = len(u) - 1
            new = [ppow(u, e, q) for e in range(2, maxD // du + 1)]
            new += [compose(u, tuple([0] * d + [1]), q) for d in range(2, maxD // du + 1)]
            new += [compose(u, B, q) for B in additive if du * (len(B) - 1) <= maxD]
            for v in new:
                if v not in S and len(v) - 1 <= maxD:
                    S.add(v); changed = True
    return S


obs = {2: {}, 3: {}, 5: {}}
for f in ("run1.out", "run2.out", "run3.out", "run4.out"):
    for l in open(f):
        m = re.match(r"(x\^\d\S*) \| (clock|power|slow-\d|undecided)", l)
        if m:
            obs[2][m.group(1)] = m.group(2)
for l in open("run6.out"):
    m = re.match(r"F_(\d) (x\^\d\S*) \| (clock|power|slow-\d|undecided)", l)
    if m:
        obs[int(m.group(1))][m.group(2)] = m.group(3)
# degree-9 undecided bases certified power in run 6 (b); degree-8 additive undecided bases are slow by Proposition E
for h in ("x^9+x+1", "x^9+x", "x^9+x^8"):
    obs[2][h] = "power"
for h in ("x^8+x^4+x", "x^8+x^4+x+1", "x^8+x^2+x", "x^8+x^2+x+1"):
    obs[2][h] = "slow-E"
for q, maxD in ((2, 10), (3, 4), (5, 3)):
    S = {pstr(h) for h in closure(q, maxD)}
    slow = {h for h, c in obs[q].items() if c.startswith("slow")}
    inS_power = sorted(h for h in S if obs[q].get(h) == "power")
    observed_range = {h for h in obs[q]}
    print(f"F_{q}: bases classified {len(observed_range)}, observed slow {len(slow)}, closure within classified range {len(S & observed_range)}")
    print("   slow outside closure:", sorted(slow - S), "| closure power:", inS_power, "| undecided left:", sorted(h for h, c in obs[q].items() if c == "undecided"))
    if q == 2:
        print("   degree-10 prediction:", sorted(h for h in S if h.startswith("x^10")))
