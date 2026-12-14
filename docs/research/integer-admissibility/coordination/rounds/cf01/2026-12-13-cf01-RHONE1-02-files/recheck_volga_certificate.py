"""Independent re-check of VOLGA1's k=3 certificate with RHONE1's own step function."""
import json, sys
def step(f): return (f ^ (f << 1) ^ (f << 2) ^ 1) >> 1 if f & 1 else f >> 1
d = json.load(open(sys.argv[1]))
edges = 0
# cycles: every listed state sequence is a closed orbit of distinct states
mine = {1: 2, 5: 4, 41: 8, 69: 8, 77: 8, 85: 8, 109: 8, 39: 16, 0b11000001: 16, 0b1011001001: 16, 0b1001011000111: 16}
found = {}
cyc_states = []
for c in d["cycles"]:
    st = c["states"]
    assert len(set(st)) == len(st) == c["length"]
    for a, b in zip(st, st[1:] + st[:1]):
        assert step(a) == b; edges += 1
    u = sum(s & 1 for s in st)
    assert u == c["odd_steps"] and c["length"] == 2 * u
    dmin = min(s.bit_length() for s in st) - 1
    assert dmin == c["minimum_degree"]
    least = min(s for s in st if s.bit_length() - 1 == dmin)
    found[least] = u
    cyc_states.append(set(st))
print("cycles verified:", len(found), "match RHONE1 Run B least elements:", found == mine)
seeds = set()
unres = {}
for r in d["seed_records"]:
    st = r["states"]; s = r["seed"]; seeds.add(s)
    assert st[0] == s
    for a, b in zip(st, st[1:]):
        assert step(a) == b; edges += 1
    if r["status"] == "resolved":
        rep = step(st[-1]) if r["transitions"] == len(st) else st[-1]
        # the path must reach one of the verified cycles
        assert any(x in cs for cs in cyc_states for x in st), s
    else:
        unres[s] = (len(st) - 1, max(x.bit_length() - 1 for x in st), st[-1].bit_length() - 1, len(set(st)) == len(st))
print("seed set is all odd polynomials of degree <= 6:", seeds == set(range(1, 128, 2)))
print("edges re-checked:", edges)
print("unresolved (seed: transitions stored, max degree, last degree, no repeat):", unres)
# continue the two unresolved seeds one step to see the cap crossing
for s, (n, *_ ) in unres.items():
    f = s
    for _ in range(n + 1): f = step(f)
    print(s, "degree after", n + 1, "steps:", f.bit_length() - 1)
