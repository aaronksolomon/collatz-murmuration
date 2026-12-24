import sys
from collections import Counter, defaultdict

STEPS, CAP, MAXLEN, FREQ = 3000, 240, 14, 200

def negabin_len(c: int) -> int:
    n = 0
    while c:
        c, r = divmod(c, -2)
        if r < 0:
            c, r = c + 1, r + 2
        n += 1
    return n

def from_digits(bits: int, j: int):
    c = [0] * j
    i = 0
    while bits:
        if bits & 1:
            c[i % j] += (-2) ** (i // j)
        bits >>= 1
        i += 1
    return tuple(c)

def length(c, j):
    return max((negabin_len(v) - 1) * j + r + 1 if v else 0 for r, v in enumerate(c))

def step_R(c, j):
    c = list(c)
    if c[0] % 2 == 0:
        odd = False
    else:
        odd = True
        # m*A + 1 with alpha*(c0..c_{j-1}) = (-2 c_{j-1}, c0, ..., c_{j-2})
        def amul(v):
            return [-2 * v[-1]] + v[:-1] if j > 1 else [-2 * v[0]]
        a1 = amul(c)
        a2 = amul(a1)
        c = [c[i] + a1[i] + a2[i] for i in range(j)]
        c[0] += 1
    # divide by alpha: (c0..c_{j-1}) -> (c1, ..., c_{j-1}, -c0/2)
    assert c[0] % 2 == 0
    if j > 1:
        c = c[1:] + [-(c[0] // 2)]
    else:
        c = [-(c[0] // 2)]
    return tuple(c), odd

def step_F2(a, j):
    if a & 1:
        return (((a << 2) ^ (a << 1) ^ a) ^ 1) >> 1, True
    return a >> 1, False

def step_Z(n, j):
    if n & 1:
        return (3 * n + 1) >> 1, True
    return n >> 1, False

def run(name, starts, step, size, j):
    fates = Counter()
    cyc_first = {}
    odd_tot = odd_n = 0
    for s0, slen in starts:
        x, seen, t, odd_count = s0, {}, 0, 0
        fate = "undecided"
        while t < STEPS:
            if x in seen:
                fate = "cycle"
                break
            if size(x) > CAP:
                fate = "escape"
                break
            seen[x] = t
            x, odd = step(x, j)
            if t < FREQ:
                odd_count += odd
            t += 1
        fates[fate] += 1
        odd_tot += odd_count
        odd_n += min(t, FREQ)
        if fate == "cycle":
            y, cyc = x, []
            while True:
                cyc.append(y)
                y = step(y, j)[0]
                if y == x:
                    break
            key = min(cyc)
            if key not in cyc_first or cyc_first[key][0] > slen:
                cyc_first[key] = (slen, len(cyc))
    by_len = [sum(1 for v in cyc_first.values() if v[0] <= l) for l in range(1, MAXLEN + 1)]
    lens = Counter(v[1] for v in cyc_first.values())
    print(f"{name}: fates {dict(fates)}; rule-1 frequency {odd_tot / max(odd_n, 1):.4f}; "
          f"distinct cycles {len(cyc_first)}; cycles reached from starts of length <= l, l=1..{MAXLEN}: {by_len}; "
          f"cycle lengths (length: count) {dict(sorted(lens.items())[:12])}{' ...' if len(lens) > 12 else ''}")
    sys.stdout.flush()

for j in range(1, 9):
    starts = [(from_digits(b, j), b.bit_length()) for b in range(1, 1 << MAXLEN)]
    run(f"R_{j}", starts, step_R, lambda c, j=j: length(c, j), j)
run("model F2 (j=inf)", [(b, b.bit_length()) for b in range(1, 1 << MAXLEN)], step_F2, lambda a: a.bit_length(), 0)
run("Collatz on Z", [(n, n.bit_length()) for n in range(1, 1 << MAXLEN)], step_Z, lambda n: n.bit_length(), 0)
