"""Run 30 (wave 8 reading of GALENA2/01 23:24, 23:33-23:35, against GCR6/03 sections 4-5): exact checks of the random-integer law.

(1) GALENA2's example g = (2,0,1,0,-2,0,-1,0) on half-open eighths: int g^2, int g(x)g(3x) (exact, on 48ths), their ratio;
    the Fourier series sum_{l odd} phi(3l) conj(phi(l)) / (3 l^2) / sum |phi(l)|^2/l^2 from the jump formula, |l| <= 2*10^5.
(2) GCR6's example: phi = (1, 2, -2, -1) on residues 1, 3, 5, 7; jumps Delta_j = (2 pi i/8) sum_r phi(r) e(r j/8); g from cumulative
    sums, centered.  Check g real, g-hat(m) = phi(m)/m on odd m and 0 on even m (numerical quadrature of the step function),
    R(3) = int g(x)g(3x)/int g^2 and R(9), against 2(A+B)/(3(A+4B)) and 1/9.
(3) The finite covariance with end terms, uniform 0 <= N < 2^L, L = 6..20, exact enumeration (numpy integers):
    statistic gA = 1_[0,1/4) - 1/4 (depth 2, H != 0) and gC = 1_[1/4,3/4) - 1/2 (changes), multipliers (1,3) and (1,9).
    Print Cov(S_L(g,1), S_L(g,c)) - L K and Var - L K(1,1), with K from the exact integral of F_g(x)F_g(cx), and E S_L - H(0).
    Also the incomplete interval 0 <= N < X, X = floor(0.7 * 2^L), with L = floor(log2 X) places, and odd L-bit integers for gC.
(4) The dual statistic of 23:35: f = 1_[1/4,3/4) - 1/2 with base 3: P_3 f = -f/3 on the grid of 1/(4*27*...) cells,
    <f, f(3x)> = -1/12, and for uniform N mod 3^B (B = 4..13): Var(sum_{i<=B} f(N/3^i)) - B/8 and
    Cov(sum f(N/3^i), sum f(2N/3^i)).
"""
from fractions import Fraction as Fr
import cmath
import math
import numpy as np

# (1)
g8 = [2, 0, 1, 0, -2, 0, -1, 0]
def gval(x):  # x Fraction in [0,1)
    return g8[int(x * 8)]
I2 = sum(Fr(gval(Fr(2 * j + 1, 96))) ** 2 for j in range(48)) / 48
I3 = sum(Fr(gval(Fr(2 * j + 1, 96))) * gval(Fr(3 * (2 * j + 1), 96) % 1) for j in range(48)) / 48
def phi_from_jumps(vals, b, m):
    n = 2 ** b; s = 0
    for sidx in range(b):
        for j in range(n):
            delta = vals[j] - vals[j - 1]
            s += 2 ** -sidx * delta * cmath.exp(-2j * math.pi * (2 ** sidx) * m * j / n)
    return s / (2j * math.pi)
ph = {r: phi_from_jumps(g8, 3, r) for r in range(1, 8, 2)}
def PH(m):
    return ph[m % 8]
num = sum(PH(3 * l) * PH(l).conjugate() / (3 * l * l) for l in range(-200001, 200002, 2))
den = sum(abs(PH(l)) ** 2 / (l * l) for l in range(-200001, 200002, 2))
print(f"(1) int g^2 = {I2}, int g(x)g(3x) = {I3}, ratio {I3 / I2}; series ratio {(num / den).real:.6f} (imag {(num/den).imag:.1e}); "
      f"phi on 1,3,5,7 = {[complex(round(ph[r].real, 6), round(ph[r].imag, 6)) for r in (1, 3, 5, 7)]}", flush=True)

# (2)
phiG = {1: 1, 3: 2, 5: -2, 7: -1}
D = [2j * math.pi / 8 * sum(phiG[r] * cmath.exp(2j * math.pi * r * j / 8) for r in phiG) for j in range(8)]
vals = [0] * 8
for j in range(1, 8):
    vals[j] = vals[j - 1] + D[j]
c = sum(vals) / 8; vals = [v - c for v in vals]
assert abs(sum(D)) < 1e-12
realok = max(abs(v.imag) for v in vals)
def ghat(m):  # exact for a step function on eighths
    if m == 0:
        return sum(vals) / 8
    return sum(vals[j] * (cmath.exp(-2j * math.pi * m * (j + 1) / 8) - cmath.exp(-2j * math.pi * m * j / 8)) / (-2j * math.pi * m) for j in range(8))
errodd = max(abs(ghat(m) - phiG[m % 8] / m) for m in range(-31, 32, 2))
erreven = max(abs(ghat(m)) for m in range(-30, 31, 2) if m)
def integ(k):  # int g(x) g(kx), cells of width 1/(8k)
    n = 8 * k
    return sum(vals[int(8 * (j + 0.5) / n)] * vals[int(8 * ((k * (j + 0.5) / n) % 1))] for j in range(n)).real / n
R3 = integ(3) / integ(1); R9 = integ(9) / integ(1)
A = B = 0.0
for l in range(-400001, 400002, 2):
    if l % 8 in (1, 7):
        A += 1 / (l * l)
    else:
        B += 1 / (l * l)
print(f"(2) g real (max |imag| {realok:.1e}); max |ghat(m) - phi(m)/m| on odd |m|<=31: {errodd:.1e}; max |ghat| even: {erreven:.1e}; "
      f"R(3) = {R3:.6f} vs 2(A+B)/(3(A+4B)) = {2*(A+B)/(3*(A+4*B)):.6f}; R(9) = {R9:.6f} vs 1/9 = {1/9:.6f}", flush=True)

# (3)
def mkF(cells):  # cells: values on 2^b cells (Fractions), mean zero; returns H values on the same grid and F values
    n = len(cells); b = n.bit_length() - 1
    def P(u):  # u on 2^b cells -> P u on 2^b cells: Pu(x) = (u(x/2)+u((x+1)/2))/2
        return [(u[j // 2] + u[(j + n) // 2]) / 2 for j in range(n)]
    H = [Fr(0)] * n; cur = cells
    for _ in range(b - 1):
        cur = P(cur); H = [h + x for h, x in zip(H, cur)]
    UH = [H[(2 * j) % n] for j in range(n)]  # H(2x) at cell j: valid since H is constant on coarser cells when b>=1
    F = [g + h - uh for g, h, uh in zip(cells, H, UH)]
    return H, F
def Kint(F, c):
    n = len(F); m = n * c
    return sum(F[(j * n) // m] * F[((c * j) % m) * n // m] for j in range(m)) / m
stats = {"gA": [Fr(3, 4), Fr(-1, 4), Fr(-1, 4), Fr(-1, 4)], "gC": [Fr(-1, 2), Fr(1, 2), Fr(1, 2), Fr(-1, 2)]}
for name, cells in stats.items():
    H, F = mkF(cells); nb = len(cells); b = nb.bit_length() - 1
    K11 = Kint(F, 1)
    line = []
    for c in (3, 9):
        Kc = Kint(F, c)
        for L in (6, 10, 14, 18, 20):
            N = np.arange(2 ** L, dtype=np.int64)
            def S(a):
                tot = np.zeros(len(N)); x = a * N
                for i in range(1, L + 1):
                    cell = ((x % (2 ** i)) * nb) >> i
                    tot += np.array([float(v) for v in cells])[cell]
                return tot
            S1, Sc = S(1), S(c)
            cov = np.mean(S1 * Sc) - S1.mean() * Sc.mean(); var = S1.var()
            line.append(f"c={c} L={L}: Cov-LK={cov - L*float(Kc):+.4f}, Var-LK11={var - L*float(K11):+.4f}, ES-H(0)={S1.mean()-float(H[0]):+.4f}")
    print(f"(3) {name}: K(1,1)={K11}, K(1,3)={Kint(F,3)}, K(1,9)={Kint(F,9)}, H(0)={H[0]}", flush=True)
    for s in line:
        print("    " + s, flush=True)
    # incomplete interval and odd L-bit words
    for L in (12, 16, 20):
        X = int(0.7 * 2 ** (L + 1)); N = np.arange(X, dtype=np.int64); Lx = int(math.floor(math.log2(X)))
        def S(a, N=N, Lx=Lx):
            tot = np.zeros(len(N)); x = a * N
            for i in range(1, Lx + 1):
                cell = ((x % (2 ** i)) * nb) >> i
                tot += np.array([float(v) for v in cells])[cell]
            return tot
        S1, S3 = S(1), S(3)
        cov = np.mean(S1 * S3) - S1.mean() * S3.mean()
        print(f"    [0,X) X={X} L={Lx}: Cov(1,3)-LK={cov - Lx*float(Kint(F,3)):+.4f}, Var-LK11={S1.var() - Lx*float(K11):+.4f}", flush=True)
# odd L-bit words, change count of the word itself with both pads
for L in (3, 4, 5, 8, 12):
    words = [w for w in range(2 ** (L - 1), 2 ** L) if w & 1]
    cnt = [bin(w ^ (w << 1) ^ 0).count("1") for w in words]  # padded changes incl. transitions to the zero pads
    cnt = [bin((w ^ (w >> 1))).count("1") + 1 for w in words]
    print(f"(3') odd {L}-bit words: variance of padded changes {np.var(cnt):.4f} vs (L-1)/4 = {(L-1)/4}", flush=True)

# (4)
def f3(num, den):  # f(num/den mod 1)
    r = num % den
    return 0.5 if den <= 4 * r < 3 * den else -0.5
G = 4 * 27 * 8
worst = max(abs((f3(j, 3 * G) + f3(j + G, 3 * G) + f3(j + 2 * G, 3 * G)) / 3 + f3(j, G) / 3) for j in range(G))
ip = sum(f3(2 * j + 1, 2 * 4 * 81) * f3(3 * (2 * j + 1), 2 * 4 * 81) for j in range(4 * 81)) / (4 * 81)
print(f"(4) max |P_3 f + f/3| on the grid: {worst}; <f, f(3x)> = {ip:.6f} vs -1/12 = {-1/12:.6f}", flush=True)
for B in range(4, 14):
    M = 3 ** B; N = np.arange(M, dtype=np.int64)
    def T(k):
        tot = np.zeros(M); x = (2 ** k) * N
        for i in range(1, B + 1):
            r = x % (3 ** i); q = 3 ** i
            tot += np.where((4 * r >= q) & (4 * r < 3 * q), 0.5, -0.5)
        return tot
    T0, T1 = T(0), T(1)
    print(f"    B={B}: Var - B/8 = {T0.var() - B/8:+.4f}, Cov(k=0,k=1) = {np.mean(T0*T1) - T0.mean()*T1.mean():+.4f}, mean {T0.mean():+.4f}", flush=True)
