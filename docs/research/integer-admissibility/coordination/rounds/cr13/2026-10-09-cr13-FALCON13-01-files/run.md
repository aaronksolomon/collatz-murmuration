# FALCON13/01 — bounded supporting verification prerecord

Date: 2026-10-09, America/Los_Angeles. Owner FALCON13. Active CR13.
Status: **preregistered before execution**; this file will receive the exact outcomes, environment and code afterwards.

## Mathematical objects and predicates

For rows (u,n) with (D=2^n-3^u>0), (0<z=n-u<u), and canonical exponent words (e_t\ge1) satisfying
(E_t=\sum_{j<t}e_j\le m_t=\lfloor tn/u\rfloor), compute:
- (M=\sum_{t<u}2^{m_t}3^{u-1-t}/D), canonical root upper bound (U=2M);
- prefix (s) forward congruence (3^s x+A_s\equiv2^{E_s}\pmod{2^{E_s+1}}), with (A_s=\sum_{j<s}3^{s-1-j}2^{E_j});
- suffix (t) backward congruence (2^{F_t}x\equiv B_t\pmod{3^t}), where (F_t=\sum_{h=1}^t f_h), (f_h=e_{u-h}), (B_1=1), (B_h=2^{f_h}B_{h-1}+3^{h-1});
- CRT root residue (r\pmod{W}), (W=2^{E_s+1}3^t); certificate (W>U) and (r=0) or (r\ge U);
- exact endpoint comparison (D\mid\rho(e)), and exact exponent-gap gcd (a=\gcd(e_t-1)) (zeros ignored by gcd).

## Preregistered bounded execution

Use one Python 3 stdlib-only inline script on local kernel/container (no Git program mutation, no network, no packages or external calls).
1. Check three hand-constructed anchors: (u=6,n=10,e=(1,2,1,2,1,3),(1,1,2,2,1,3)) with (s=t=1); (u=5,n=8,e=(1,1,2,2,2)), (s=t=2). Verify legality, gcd=1, CRT residue, (U), and endpoint fraction.
2. Optional deterministic finite witness discovery over (4\le u\le10), (u<n<2u) and (D>0), accepting prime (D) only via exact trial division; enumerate all legal compositions (e_t\ge1), and (s,t\in\{1,2,3\}) with (s+t<u). Seek the first row / boundary code with at least two distinct legal exact-gcd-1 words, CRT certificate (W>U) and (r\notin(0,U)), and report (or report none).
3. Check the algebraic Mersenne absorption claim only on the explicit illustrative row (a=3,u=12,k=3,n=21) with (Q=7), and on a few odd/even (a\le9), (u\le24); numerical checks are illustrative, not proof.

Execution ceiling: under 1 million legal words and fewer than 10 million simple integer arithmetic operations; if exceeded, abort and report truncated. No asymptotic or large search. Preserve finite outputs inline in this run record and findings in owned work. Independent review is still required for any promoted theorem.



## Execution and exact finite output

Executed once after this prerecord using Python 3.13.5 (stdlib only; the container
has 3.13 rather than the repository's preferred 3.12). No installed packages,
network, repository checkout mutation or external models. All calculations are
integer exact. The optional prime-row scan stopped at its first success, not
at a time budget. It inspected **1 prime row, 5 canonical legal words, 2 boundary
groups, 1 group with at least two exact-gcd-one words** before success.

| Row | Exact-gcd-one legal word | (s,t) | D | M | (r,W) | End root rho/D | CRT window certificate |
|---|---|---|---|---|---|---|---|
| (u,n)=(6,10) | (1,2,1,2,1,3) | (1,1) | 295 | 23/5 | (11,12) | 217/59 | 11 > 46/5 |
| (6,10) | (1,1,2,2,1,3) | (1,1) | 295 | 23/5 | (11,12) | 977/295 | 11 > 46/5 |
| (5,8) | (1,1,2,2,2) | (2,2) | 13, prime | 319/13 | (55,72) | 283/13 | 55 > 638/13 |
| (4,7) | (1,1,3,2) | (1,1) | 47, prime | 101/47 | (7,12) | 89/47 | 7 > 202/47 |
| (4,7) | (1,2,2,2) | (1,1) | 47, prime | 101/47 | (7,12) | 101/47 | 7 > 202/47 |

The two (4,7) words share their prefix (1), suffix (2) and both fail the
short-boundary integer-root test. They are distinct legal full words with
distinct rooted numerators modulo 47 (42 versus 7); the boundary certificate
does not reconstruct the word or endpoint. **This row is below the known
nontrivial-cycle basin cutoff, so it is a properness calibration, not new
cycle-facing coverage.** The same qualification holds for the other small rows.

Absorption parameter check: a=3,u=12,k=3,n=21 gives
Q=7, D=1565711=7·223673, and legal quotient-mechanical
word e=(1,1,1,4,1,1,1,4,1,1,1,4) has exact gap gcd 3 but fails
the full endpoint test (rho modulo D = 599634). For a=2,4,6,8,
3 divides Q while 3 does not divide D; for odd a=3,5,7,9 the
multiplicative orders of 3·2⁻¹ mod Q are 6,30,126,36 respectively
(all even). These are numerical sanity checks of a separate proof.

### Reproduction (bounded all-integer core)

~~~python
from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))

def row(u, n):
    D = 2**n - 3**u
    m = [t*n//u for t in range(u)]
    mnum = sum(2**m[t] * 3**(u-1-t) for t in range(u))
    return D, mnum, m

def boundary(e, s, t):
    u = len(e)
    E = [0]
    for v in e:
        E.append(E[-1] + v)
    A = sum(3**(s-1-j) * 2**E[j] for j in range(s))
    m2 = 2**(E[s] + 1)
    r2 = ((2**E[s]-A) * pow(3**s, -1, m2)) % m2
    B = F = 0
    for h in range(1, t+1):
        f = e[u-h]
        F += f
        B = 2**f * B + 3**(h-1)
    m3 = 3**t
    r3 = B * pow(2**F, -1, m3) % m3
    r = r2 + m2 * ((r3-r2)*pow(m2,-1,m3) % m3)
    return r, m2*m3

def legal(u, n):
    z = n-u
    q = [t*z//u for t in range(u+1)]
    b = [0]*u
    def recur(t, used):
        if t == u-1:
            b[t] = z-used
            yield tuple(1+x for x in b)
            return
        for next_used in range(used, q[t+1]+1):
            b[t] = next_used-used
            yield from recur(t+1, next_used)
    yield from recur(0, 0)

def check(u,n,e,s,t):
    D, mnum, m = row(u,n)
    E = 0
    for i,v in enumerate(e):
        assert E <= m[i]
        E += v
    assert E == n
    g = 0
    for v in e:
        g = gcd(g, v-1)
    assert g == 1
    r,W = boundary(e,s,t)
    assert W*D > 2*mnum and (r==0 or r*D >= 2*mnum)
    return D,mnum,r,W

for u,n,e,s,t in [
    (4,7,(1,1,3,2),1,1), (4,7,(1,2,2,2),1,1),
    (5,8,(1,1,2,2,2),2,2),
    (6,10,(1,2,1,2,1,3),1,1),
    (6,10,(1,1,2,2,1,3),1,1)]:
    print((u,n,e,s,t),check(u,n,e,s,t))
~~~

Remainder: the scan proof burden is **only finite reproducibility** and local
nonreconstructive properness; no global population, large-row, or prime-family
asymptotic conclusion follows. Independent semantic proof review is pending.
