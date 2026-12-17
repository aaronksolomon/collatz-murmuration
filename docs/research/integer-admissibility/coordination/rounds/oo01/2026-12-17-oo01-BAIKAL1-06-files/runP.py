"""Run P: check the degree-7 witness of ONEGA1/02 Proposition W with my own transducer."""
import sys
from collections import Counter

sys.path.insert(0, "../2026-12-14-oo01-BAIKAL1-01-files")
from f2 import M, deg, divmod2, mul, power  # noqa: E402
from runB import closure  # noqa: E402

states, order, edges, closed = closure((1, 0))
idx = {s: i for i, s in enumerate(order)}


def G(i, A):
    t, u, e, q = edges[(order[i], A & 1)]
    return idx[t], mul(power(M, e), A >> 1) ^ q


W = [(233, 2, 2, "11011101", 4, "10000100"), (233, 3, 4, "10000100", 4, "11100111"), (233, 4, 4, "11100111", 0, "10101101"),
     (139, 0, 0, "10001011", 2, "11101100"), (175, 0, 0, "10101111", 2, "11010011"), (161, 0, 0, "10100001", 0, "11011001"),
     (161, 1, 0, "11011001", 0, "10000011"), (161, 3, 2, "11100010", 0, "10101011")]
bad = 0
for entry, step, s, src, s2, tgt in W:
    assert deg(entry) == 7 and entry & 1 and divmod2(entry, M)[1] == 0
    i, A = 0, entry
    for _ in range(step):
        assert not (i == 0 and A & 1 == 0)
        i, A = G(*G(i, A))
    ok = (i, A) == (s, int(src, 2)) and not (i == 0 and A & 1 == 0)
    j, B = G(*G(i, A))
    ok = ok and (j, B) == (s2, int(tgt, 2))
    bad += not ok
print("transitions on the stated runs:", len(W), "failures:", bad)
src_states = Counter(w[2] for w in W)
tgt_states = Counter(w[4] for w in W)
print("state multisets equal:", src_states == tgt_states, dict(src_states))
for s in (0, 2, 4):
    cs = [sum(int(w[3][k]) for w in W if w[2] == s) for k in range(8)]
    ct = [sum(int(w[5][k]) for w in W if w[4] == s) for k in range(8)]
    print(f"S{s} column sums sources {cs} targets {ct} equal: {cs == ct}")
