"""ONEGA1/02 run S: base 11. Usage: python3 base11.py systems.json"""
import json
import sys

from poly import deg, mod, mul, power, spread

sysd = json.load(open(sys.argv[1]))["m11"]
M, T, Y = 0b111, 0b11, 0b1011
CELLS = {}
for key, (s2, e, B, u) in sysd["cells"].items():
    s, a = map(int, key.split(","))
    CELLS[(s, a)] = (s2, e, B)
ok = True


def check(c, what):
    global ok
    if not c:
        ok = False
        print("FAIL:", what)


def block(s, A):
    s2, e, B = CELLS[(s, A & 1)]
    return s2, (mul(M, A >> 1) if e else A >> 1) ^ B


def H(h):
    return mul(M, h) >> 1 if h & 1 == 0 else (h ^ T) >> 1


def Hn(h, n):
    for _ in range(n):
        h = H(h)
    return h


def at1(p):
    return bin(p).count("1") & 1


root = lambda A: mul(Y, spread(A, 4))
# (1) Proposition 17
check(block(0, 38) == (0, 121), "38 -> 121 by the loop")
check(block(0, 121) == (1, 60) and block(1, 60) == (0, 91), "121 -> (1,60) -> (0,91)")
cyc = [(0, 91), (1, 45), (2, 96), (3, 48), (2, 72), (3, 36), (2, 126), (3, 63), (5, 94), (7, 204),
       (2, 102), (3, 51), (5, 76), (7, 243), (5, 121), (1, 60), (0, 91)]
for p, q in zip(cyc, cyc[1:]):
    check(block(*p) == q, f"cycle step {p}")
check(len(set(cyc[:-1])) == 16, "sixteen distinct pairs")
check(block(5, 121) == (1, 60), "(5,121) -> (1,60)")
check(all(at1(A) == 1 for A in (38, 121, 91)) and mod(Y, mul(T, T)) == 1, "native: A(1) = 1 and Y = 1 mod t^2")
check(all(mod(root(A), mul(T, T)) == 1 for A in (38, 121, 91)), "the three roots are 1 mod t^2")
check(Hn(root(38), 4) == root(121) and Hn(root(121), 8) == root(91), "direct: H^4, H^8")
h, first = root(91), None
for n in range(1, 65):
    h = H(h)
    if h == root(91) and first is None:
        first = n
check(first == 64, f"direct: least return of Y*91^4 is 64 steps (found {first})")
orbit = set()
h = root(91)
for _ in range(64):
    orbit.add(h)
    h = H(h)
check(root(121) not in orbit, "Y*121^4 is not on the cycle")
check(deg(121) == 6 and deg(91) == 6 and mod(121, M) == 0 and mod(91, M) == 1, "degrees and residues")
arrivals = [(ed, CELLS[ed]) for ed in CELLS if CELLS[ed][0] == 0 and ed != (0, 0)]
check(all(e == 1 and mod(B, M) == 1 for _, (_, e, B) in arrivals), f"non-loop arrivals at the root: {arrivals}")
print("(1) Proposition 17: all identities hold, by the table and by direct iteration of H; non-loop arrivals:", arrivals)

# (2) the matched pair
A2 = 121 ^ mul(mul(0b100, M), T)
check(A2 == 93, "93 = 121 + x^2 m t")
for A in (121, 93):
    check(A & 3 == 1 and mod(A, M) == 0 and at1(A) == 1 and deg(A) == 6, f"{A}: native odd multiple of m, degree 6, 1 mod x^2")
    s1, A1 = block(0, A)
    s2_, R = block(s1, A1)
    check((s1, s2_) == (1, 0) and R == 1 ^ (mul(M, A ^ 1) >> 2), f"{A}: route 0,1,0 and R(A) = 1 + m(A+1)/x^2")
    check(deg(R) == 6 and mod(R, M) == 1, "returned value: degree 6, residue 1")
    print(f"    R({A}) = {R}, {'even' if R & 1 == 0 else 'odd'}")
check(block(*block(0, 121))[1] == 91 and block(*block(0, 93))[1] & 1 == 0, "121 -> 91 (trapped root), 93 -> even root")
print("(2) section 8: the matched pair 121, 93 is as stated")

# (3) captured entries by degree
print("(3) degree, entries, captured, captured and native, undecided, distinct cycles reached, longest capture time in blocks")
for d in range(2, 19):
    cap = nat = und = longest = 0
    cycles = set()
    for C in range(1 << (d - 2), 1 << (d - 1)):
        A0 = mul(M, C)
        s, A, n, seen = 0, A0, 0, {}
        while True:
            if (s, A & 1) == (0, 0):
                break
            if (s, A) in seen:
                cap += 1
                nat += at1(A0)
                longest = max(longest, n)
                # canonical representative of the cycle
                rep, cur = (s, A), block(s, A)
                while cur != (s, A):
                    rep = min(rep, cur)
                    cur = block(*cur)
                cycles.add(rep)
                break
            if n > 200000:
                und += 1
                break
            seen[(s, A)] = n
            s, A = block(s, A)
            n += 1
    print("   ", d, 1 << (d - 2), cap, nat, und, len(cycles), longest)

# (4) the least case
h0 = root(0b10)
check(Hn(h0, 4) == root(M) and mod(h0, mul(T, T)) == 1, "H^4(Y x^4) = Y m^4, native")
h, seen, n = root(M), {}, 0
while h not in seen:
    seen[h] = n
    h = H(h)
    n += 1
f0 = (h0 ^ 1)
from poly import divmod2
f0q, f0r = divmod2(f0, mul(T, T))
print(f"(4) the entry m: Y*m^4 is eventually periodic under H, preperiod {seen[h]}, period {n - seen[h]},"
      f" largest degree met {max(deg(v) for v in seen)}; it is H^4 of Y*x^4, that is of f = {f0q} (remainder {f0r}), degree {deg(f0q)}")
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
