"""Run U: captured entries of the system (11, 0, 4), by degree."""
from coset import System
from f2 import M, mul

S = System(11, 0, 4)
TAB = {(s, a): S.cells[(s, a)] for s in range(len(S.states)) for a in (0, 1)}
out = []
for d in range(2, 16):
    cap = und = 0
    for C in range(1 << (d - 2), 1 << (d - 1)):
        A = (C << 2) ^ (C << 1) ^ C
        s, seen, n = 0, set(), 0
        if A & 1 == 0:
            continue  # an even entry takes the root loop at once: released
        while True:
            if (s, A) in seen:
                cap += 1
                break
            seen.add((s, A))
            t, e, B, u = TAB[(s, A & 1)]
            A1 = A >> 1
            if e:
                A1 = A1 ^ (A1 << 1) ^ (A1 << 2)
            s, A = t, A1 ^ B
            n += 1
            if s == 0 and A & 1 == 0:
                break
            if n > 5000:
                und += 1
                break
    out.append(cap)
    assert und == 0
print("captured entries, degrees 2..15:", out)
print("equal to ONEGA1/02:", out == [1, 0, 0, 0, 1, 0, 6, 3, 4, 12, 22, 40, 107, 205])
