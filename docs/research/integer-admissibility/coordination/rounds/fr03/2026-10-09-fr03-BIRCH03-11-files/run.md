# BIRCH03/11 — bounded closed-form GC85 audit prerecord

- Date/identity: 2026-10-09, BIRCH03, original verified claim token in BIRCH03/01.
- Scientific question: At the genuine fixed row, does the accepted FR02-R6 closed terminal-saturation inventory at a common absolute source modulus \(2^{85}\), combined **on the same actual selected reset sources** with their endpoint legality \(h\ge\max(0,\ell+Q-C)\), give a strict single-population mass upper bound below \(583575000/68\)? Focus on the first lengths adjacent to GC85/09, including exact arithmetic corrections in BIRCH03/10-rev.
- Predicate: Conditional on GC85's still-unreviewed cross-cell global stopped-code transfer. A numerical inequality is a *candidate theorem input*, not an independently proved root-to-code inclusion or genuine cycle exclusion.
- Domain: \(\ell=40,\ldots,63\); integer renewal \(r_{\min}(\ell)\le r\le47\); \(0\le Q\le\lfloor(3r+29-2\ell)/5\rfloor\); exact \(n,u,z\) from FR03; \(L=85-r\); \(N(L,Q)\) is the accepted binomial formula, not enumerated trajectories. Test only cases \(r+2\ell\ge85\), true throughout this preregistered domain.
- Observation: For a fixed \((\ell,r,Q)\), charge at most \(N(85-r,Q)\) *actual source integers*, each weight \(<2^{-\max(0,\ell+Q-\lceil(r+\ell)z/u\rceil)}\). Summing **over disjoint exact Q strata** (not multiplying independent populations) is an overcount and therefore a safe analytic candidate upper bound. Separately audit unweighted GC85/09 table and proposed \(\ell=58,59\) grouped bounds.
- Command: one bounded CPython3 stdlib script using math.comb and fractions.Fraction implementing precisely the above finite sums and printing table entries/inequality flags, with no filesystem writes except this subsequent documented return; no Collatz orbit generator, sampling, randomization, library install or external network. Exact code and outputs will be added to this owned run.md at completion.
- Bounds: at most 24 lengths, 47 renewal values, 50 excess values and 50 binomial terms each (actual substantially smaller); 1 process, ≤15 seconds expected execution, <100 MB memory; abort on any unexpected huge domain, import need, or inconsistent formula. Checkpoints: print N(41,7)=353630, N(41,8)=843944 from BIRCH03/10-rev, list per-length exact upper bounds, and preserve first non-firing/residual length. No parallel or expanded work authorized.
- Environment: this ChatGPT execution's container-backed Linux Python3 standard library. Date and freeze: published before running the finite audit; later results appended with verification and exact source cutoffs. No peer or canonical files to be modified.
- Initial state: **prerecorded, not yet executed**.


## Completed finite audit — 2026-10-09

The preregistered local CPython3 standard-library script ran once successfully with no trajectory enumeration or network/installation. It evaluated the accepted closed stopped-code sum at the exact fixed-row parameters and an overcounting weighted source-capacity envelope. The independent semantic transfer from local R6 congruence to the global source interval remains **unreviewed**, so a strict arithmetic inequality here is not by itself a promoted theorem.

Executed code (complete substance, exact integers and rational arithmetic):

~~~python
from math import comb
from fractions import Fraction
u, z = 137528045312, 80448749305
threshold = Fraction(583575000, 68)
def code_count(L, q):
    total = 0
    for j in range((L-q+1)//2, (L+1)//2+1):
        c = min(q, L-2*j+1)
        if j >= 1 and c >= 0:
            total += comb(c+j-1, j-1)
    return total
assert code_count(41,7) == 353630
assert code_count(41,8) == 843944
for ell in range(40,64):
    rlo = (2*ell-29+2)//3
    count = 0
    w = Fraction(0)
    for r in range(rlo,48):
        qmax = (3*r+29-2*ell)//5
        if qmax < 0:
            continue
        L = 85-r
        count += code_count(L,qmax)
        C = ((r+ell)*z+u-1)//u
        for Q in range(qmax+1):
            h = max(0,ell+Q-C)
            w += Fraction(code_count(L,Q), 2**h)
    print(ell, count, w, w < threshold)
~~~

Exact output: the first column is selected common length; the second is **unweighted** global candidate source capacity; the third is the **overcounting but same-Q-stratified height-weighted** selected mass capacity. A value below threshold is **conditional on the unreviewed GC85 code transfer**, not a proof of root/head existence.

| ell | source-cap | weighted upper (exact rational) | Below compulsory threshold? |
|---:|---:|---:|:---:|
| 40 | 953649498 | 20539298577/128 | no |
| 41 | 771998824 | 15671745359/128 | no |
| 42 | 624406426 | 12301276189/128 | no |
| 43 | 502736918 | 9256790307/128 | no |
| 44 | 404236666 | 7146774993/128 | no |
| 45 | 325773069 | 2613416723/64 | no |
| 46 | 259768818 | 3909997739/128 | no |
| 47 | 207228111 | 686900265/32 | no |
| 48 | 163311541 | 992530329/64 | no |
| 49 | 128764514 | 190107935/16 | no |
| 50 | 102619025 | **1073201355/128** | **yes** |
| 51 | 79492567 | 793708337/128 | yes |
| 52 | 61971215 | 536177495/128 | yes |
| 53 | 46906796 | 189774451/64 | yes |
| 54 | 35825726 | 146549979/64 | yes |
| 55 | 28237738 | 99743785/64 | yes |
| 56 | 20800518 | 71776969/64 | yes |
| 57 | 15669463 | 45777915/64 | yes |
| 58 | 11071526 | 61761045/128 | yes |
| 59 | 8081475 | 47141929/128 | yes |
| 60 | 6338462 | 30537479/128 | yes |
| 61 | 4302498 | 20839965/128 | yes |
| 62 | 3092603 | 3092867/32 | yes |
| 63 | 1959093 | 3871997/64 | yes |

**Exact tight-face check:** for \(\ell=50\), the code-derived upper is \(1073201355/128\), while accepted ARR lower mass is \(583575000/68=145893750/17\). The strict difference, lower minus upper, is
\[
\frac{145893750}{17}-\frac{1073201355}{128}
=\frac{429976965}{2176}>0.
\]
For \(\ell=49\) the derived upper \(190107935/16\) is larger than the lower, so the **method does not fire** there. This is a method-boundary witness, not evidence a cycle exists at length 49.

**Independent analytic monotonicity to reduce certificate size:** for fixed r, \(q_r(\ell)=\lfloor(3r+29-2\ell)/5\rfloor\) is nonincreasing as \(\ell\) grows, while \(C_{r,\ell}=\lceil(r+\ell)z/u\rceil\) grows by at most one per increment of \(\ell\) because \(0<z/u<1\). Thus \(\ell+Q-C_{r,\ell}\) is nondecreasing and every nonnegative summand \(N(85-r,Q)2^{-\max(0,\ell+Q-C_{r,\ell})}\) cannot increase. Admissible r and Q ranges only shrink. Consequently the weighted cap is nonincreasing on \(\ell=50,\ldots,63\). **The single exact ell50 inequality proves the entire advertised length-50-to-63 conditional exclusion**, provided the GC85 source injection is semantically sound.

Run result: **completed, recorded**. No external run, sampling, Collatz cycles or genuine witness tested. The code makes no claim of independent mathematical review; a separate noncoauthor must audit original R6 code-to-residue semantics, same-root across-cell transfer, and the endpoint-height inequality before canonical promotion.
