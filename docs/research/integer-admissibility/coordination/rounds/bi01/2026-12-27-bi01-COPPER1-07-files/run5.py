# BI01 COPPER1/07 run 5.  Long seeds: families built to stay poor, random controls, and annealing.
# S_J(N) = sum_{t<J} changes(3^t N); F(J) = S_J(1).  Prints the least S_J(N)/F(J) in each family.
import random, math, sys, time
random.seed(20261227)
def chg(n): return bin(n ^ (n >> 1)).count('1') + (n & 1)
def S(N, J):
    tot = 0; n = N
    for _ in range(J):
        tot += chg(n); n *= 3
    return tot
JS = (64, 128, 256)
F = {J: S(1, J) for J in JS}
fam = {}
def add(name, label, N):
    if N > 1 and N % 2 == 1: fam.setdefault(name, []).append((label, N))
for a in list(range(3, 65)) + [80, 96, 128, 160, 192, 256, 320, 384, 512]:
    add('a: 2^a+1', f'2^{a}+1', (1 << a) + 1); add('a: 2^a-1', f'2^{a}-1', (1 << a) - 1)
for j in range(1, 7):
    for odd in (1, 3, 5, 7, 9, 11):
        a = 3 ** (j - 1) * odd
        if a <= 800: add('b: (2^a+1)/3^j', f'(2^{a}+1)/3^{j}', ((1 << a) + 1) // 3 ** j)
        a2 = 2 * a
        if a2 <= 800 and ((1 << a2) - 1) % 3 ** j == 0: add('b: (2^a-1)/3^j', f'(2^{a2}-1)/3^{j}', ((1 << a2) - 1) // 3 ** j)
grid = list(range(8, 257, 8))
for a in grid:
    for b in grid:
        if b < a:
            for sb in (1, -1):
                for s0 in (1, -1):
                    add('c: 2^a +- 2^b +- 1', f'2^{a}{"+" if sb>0 else "-"}2^{b}{"+" if s0>0 else "-"}1', (1 << a) + sb * (1 << b) + s0)
for r in range(1, 7):
    for blk in range(1, 1 << r, 2):
        for total in (64, 128, 256):
            reps = total // r; N = 0
            for i in range(reps): N |= blk << (i * r)
            add('d: periodic, block of r<=6 bits', f'block {blk:b} (r={r}) x{reps}', N)
for q in (1, 5, 7, 11, 13):
    for j in range(1, 9):
        for B in (64, 128, 256):
            add('e: q/3^j modulo 2^B', f'{q}/3^{j} mod 2^{B}', (q * pow(3 ** j, -1, 1 << B)) % (1 << B))
for bits in (8, 16, 32, 64, 128, 256):
    for i in range(200):
        add(f'f: random, {bits} bits', f'random {bits} #{i}', random.getrandbits(bits) | 1 | (1 << (bits - 1)))
for k in range(1, 40): add('g: powers of 3', f'3^{k}', 3 ** k)
for N in range(3, 4096, 2):
    if N % 3: add('h: all N < 4096 prime to 3', str(N), N)
print("# run5: F(64), F(128), F(256) =", F[64], F[128], F[256])
print("# family | seeds | for J=64,128,256: least S_J/F(J) (seed) ; for random families also the median")
for name in fam:
    out = []
    for J in JS:
        vals = sorted((S(N, J) / F[J], lab) for lab, N in fam[name])
        med = vals[len(vals) // 2][0]
        out.append(f"J={J}: {vals[0][0]:.4f} ({vals[0][1]})" + (f" med {med:.3f}" if name.startswith('f') else ""))
    print(f"{name} | {len(fam[name])} | " + " ; ".join(out))
# annealing on seeds of exactly L0 bits
print("# annealing: L0 bits, J, restarts 3 x 20000 steps: best S_J/F(J), best seed (hex), start ratio")
t0 = time.time()
for L0 in (12, 24, 48, 96):
    for J in (64, 128):
        best = (9e9, None); starts = []
        for rs in range(3):
            N = random.getrandbits(L0) | 1 | (1 << (L0 - 1)); cur = S(N, J); starts.append(cur / F[J])
            steps = 20000
            for it in range(steps):
                T = 3.0 * (0.1 / 3.0) ** (it / steps) * (J / 64)
                M2 = N ^ (1 << random.randint(1, L0 - 2)); c2 = S(M2, J)
                if c2 <= cur or random.random() < math.exp((cur - c2) / T): N, cur = M2, c2
                if cur < best[0]: best = (cur, N)
        print(f"{L0:3d} {J:4d}  best {best[0]/F[J]:.4f}  {best[1]:x}  starts {' '.join(f'{x:.3f}' for x in starts)}")
print(f"# annealing time {time.time()-t0:.0f} s")
