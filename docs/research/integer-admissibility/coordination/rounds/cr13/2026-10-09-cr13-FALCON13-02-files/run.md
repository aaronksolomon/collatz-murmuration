# FALCON13/02 bounded witness verification (prerecord)

Date: 2026-10-09 America/Los_Angeles. Author FALCON13. Explicitly active CR13 theory round; supporting local Python exact arithmetic within standing bounded-code permission. The mathematical theorem is analytic; finite checks are falsification/sanity only, not proof.

## Preregister before execution

**Domain:** upper convergent illustrative rows (u,n)=(41,65) and (306,485), D=2^n-3^u>0, a=1, k=n-u, q_t=floor(tk/u), c_t=q_{t+1}-q_t. A=ceil(u/3), B=floor(2u/3), T0={t in [A,B]:c_t=0}. Test deterministic nonempty subsets T: empty, all of T0, every other member, and its complement (do not enumerate powerset). Set H_t=1 exactly at selected times; word e_t=1+c_t+H_t-H_{t+1}; E_t=sum_{j<t}e_j. s=t=floor((log_2 u)/2) (Python integer bit_length may produce off-by-one if substituted; use floor(log2 u)=u.bit_length()-1 then floor half).

**Predicates:** canonical E_t<=m_t, H>=0, e in {1,2}, gcd(e_t-1)=1, gcd(u,k)=1, Cq=2|T|; all phase rational numerator bounds X_j>=M/2 at every j; compute first/suffix CRT residues (using formulas in FALCON13-JC1), W/M, and choose one integer x in (M/2,M) congruent CRT. Assert observed forward and backward odd history and positivity; display the minimum observed state and exact numerator residues mod D for those few H.

**Limits:** at most 4 words per 2 rows, 306 odd-cycle phases per word; at most 5,000 iterations of 306-term big-integer sums, integer bit length ~1000, no enumeration of whole family; Python stdlib only, 15-second local compute budget, abort with explicit partial counts if exceeded. No installs/external/paid model calls or repository mutation from the code. After execution append exact output and reproduction snippet to this file.

**Potential falsifiers:** central zero sites can be consecutive, e not binary, Cq not 2|T|, canonical/root bounds fail, CRT has no root in window on illustrated rows, backward formula fails, the row is not an upper rational approximation. Any counterexample stops promotion and corrects the mathematical proof. For small rows the basin K>2^71 cannot be met; the proof promises it only asymptotically.


## Executed finite check (after prerecord; Python 3.13.5 stdlib)

An actual local exact-integer Python execution checked 4 deterministic subsets on each of the two preregistered rows (no exhaustive subset enumeration and no external jobs). The code computed every cyclic rational numerator, asserted \(2\rho_j\ge\rho_{\rm mech}\) for every phase, canonical legality, binary exponents, exact gcd one, pairwise state distinction, and \(C_q=2|T|\); checked CRT and the exact positive odd forward and backward integer histories.

| \((u,n)\) | central sites \(N\) | subset \(|T|\) | \(C_q\) | \(s=t\) | CRT \(r\bmod W\) | common \(x\in(M/2,M)\) | \(\rho_0\bmod D\) |
|---|---:|---:|---:|---:|---|---:|---|
| (41,65) | 6 | 0 | 0 | 2 | 91 mod 144 | 523 | 58670268004859192 |
| (41,65) | 6 | 6 | 12 | 2 | 91 mod 144 | 523 | 164023793407475668 |
| (41,65) | 6 | 3 (even sites) | 6 | 2 | 91 mod 144 | 523 | 15506423747816896 |
| (41,65) | 6 | 3 (odd sites) | 6 | 2 | 91 mod 144 | 523 | 207187637664517964 |
| (306,485) | 43 | 0 | 0 | 4 | 9595 mod 10368 | 40699 | 6645330620515616393364125874218247111806634501394389408147106106007622911535143295774413491813796893452178491220787895537817483533493629866423 |
| (306,485) | 43 | 43 | 86 | 4 | 9595 mod 10368 | 40699 | 93305266345150988291348083822869965180942123881109739455802718818898306281773428365055204840164349579247439813254056971172029370503286156522542 |
| (306,485) | 43 | 22 | 44 | 4 | 9595 mod 10368 | 40699 | 51089896657511655968402309631107628473291599023922115977474141216698265787594001298628871060704424829937905399093896911429834514916325873791766 |
| (306,485) | 43 | 21 | 42 | 4 | 9595 mod 10368 | 40699 | 48860700308154948716309900065980583819457159358582012886475683708207663405714570362200747271273721642761712905380947955280012339120453912597199 |

Additional exact checks: \(D>0\), \(\gcd(u,k)=1\), all 41 or 306 rational cyclic numerator values are distinct on each word; \(M\) is approximately \(867.139528\) and \(72058.065109\), respectively. The minimum of all observed positive integer local states equals the common root \(523\) or \(40699\); neither small row meets \(K=2^{71}\), as the construction only guarantees that for asymptotically large upper convergents. Every displayed endpoint remainder is nonzero, but this is a sample, not a family-wide exclusion.

### Core reproducible verification procedure

~~~python
from math import gcd

def inspect(u, n):
    k, D = n-u, 2**n-3**u
    q = [j*k//u for j in range(u+1)]
    c = [q[j+1]-q[j] for j in range(u)]
    m = [j*n//u for j in range(u)]
    mech = sum(2**m[j]*3**(u-1-j) for j in range(u))
    A,B = (u+2)//3,2*u//3
    sites = [j for j in range(A,B+1) if c[j]==0]
    s = (u.bit_length()-1)//2
    for subset in [[], sites, sites[::2], sites[1::2]]:
        H = [int(j in subset) for j in range(u+1)]
        e = [1+c[j]+H[j]-H[j+1] for j in range(u)]
        E = [0]
        for v in e: E.append(E[-1]+v)
        assert E[-1]==n and all(E[j]<=m[j] for j in range(u))
        assert all(v in (1,2) for v in e) and gcd(*(v-1 for v in e))==1
        assert sum(H[j]!=H[j+1] for j in range(u))==2*len(subset)
        rho = []
        for j in range(u):
            N, cum = 0, 0
            for h in range(u):
                N += 2**cum*3**(u-1-h)
                cum += e[(j+h)%u]
            assert 2*N >= mech
            rho.append(N)
        assert len(set(rho))==u
        pref = sum(3**(s-1-j)*2**E[j] for j in range(s))
        m2=2**(E[s]+1)
        r2=(2**E[s]-pref)*pow(3**s,-1,m2)%m2
        F=0; Btail=0
        for h in range(1,s+1):
            f=e[u-h]; F+=f
            Btail=2**f*Btail+3**(h-1)
        m3=3**s
        r3=Btail*pow(2**F,-1,m3)%m3
        W=m2*m3
        r=(r2 + m2*((r3-r2)*pow(m2,-1,m3)%m3))%W
        lower=mech//(2*D)+1; upper=(mech-1)//D
        x=r+max(0,(lower-r+W-1)//W)*W
        assert lower<=x<=upper
        y=x
        for v in e[:s]:
            assert (3*y+1)%(2**v)==0
            y=(3*y+1)//(2**v)
            assert y>0 and y%2
        y=x
        for v in reversed(e[-s:]):
            assert (2**v*y-1)%3==0
            y=(2**v*y-1)//3
            assert y>0 and y%2
        print(u,n,len(sites),len(subset),r,W,x,rho[0]%D)
inspect(41,65)
inspect(306,485)
~~~

**Run outcome:** all checks passed. Four sampled subsets per row. No expensive search, other code, network calls or repository changes by the Python execution. Mathematical generality depends on the symbolic proof, not these finite tests.


## Prerecord B — finite connector calibration, after board amendment

**Scientific claim being probed:** On positive upper-approximation rows,
canonical legal exact-weight binary words can jointly have complete
past-factor separation at the imported TRA/IAQH depth and a common
(two-ended) integer-root cylinder inside the licensed mechanical window;
failure at these small rows does not refute the asymptotic local-lemma
construction. This tests the same-word, same-root joint *relaxation*, not
Collatz cycles.

**Inputs:** Only (u,n)=(41,65) and (306,485); D>0,
k=n-u, a=1, exact k ones in b=e-1. Randomized deterministic-seed
fixed-weight word proposals, maximum-centered-prefix canonical rotation,
full exact legal H; cyclic binary factors at
s=ceil((7/4) ln u) and at the actual
s_h=min{r:3^r D>=2^(Hmax+1) rho_mech}.
Define two-sided local windows d=1 for u=41, d=3 for u=306,
with guard d+1 backwards. Choose x in [M/4,M/2] satisfying
the exact forward 2-adic and backward 3-adic CRT residue;
validate actual odd local states, no full-cycle claim.

**Command / algorithm:** Python 3 stdlib-only code, fixed seed 13132026,
no installations, network, paid resources or repository program mutation.
First sample 200 uniform fixed-weight binary words per row, inspect
cyclic length-s and length-s_h collisions; then run up to
5 deterministic annealing restarts of at most 25000 swap proposals
per row, minimizing pair-collision count at length s. Record best
word/exponent data (or closest falsifier), counts, Hmax, p_b,
CRT window and x availability, exact endpoint remainder.
The annealer is a heuristic: absence of a word proves nothing.

**Limits:** 2 rows, <=125000 binary swaps per row, <=400 random samples,
u<=306, length-s windows <=306, at most 20 million basic word-pair
comparisons/small-state checks; terminate early on perfect witness or
document stopped limit. All numerical claims labeled finite and scoped.
Preserve a complete reproducible script/seed and exact witness if found.
No fresh generic/source theorem is inferred from the run.

**Possible falsifiers:** invalid legality from canonical rotation;
binary alphabet or exact gcd violated; alleged unique factors fail
at imported s_h; positive root CRT class misses the licensed
window; local predecessor parity/integrality or cap fails;
the chosen word's actual full endpoint accidentally integral (report,
do not suppress); factor-perfect s not found before budget (report as
limit not impossibility).


## Prerecord C — height-two genuine factor-language attachment

**New discriminator, distinct from prerecord B:** KITE13's exact h=2
transfer grammar has growth above sqrt(3) on the cycle-facing (u,k)
=(306,179) row. Test whether a **single actual canonically legal
binary word with Hmax=2** can realize all 306 distinct cyclic
length-s_h past factors at the correct h=2 root cap depth,
where \(s_h=\lceil\log_3(8M)\rceil=13\) for this row.
This would show capacity has at least one legal representative,
but not any endpoint-integral cycle or an asymptotic transfer.

**Method:** bounded Python 3 stdlib random legal H-paths
under exact height range 0,1,2, transitions c=1 permit
stay/rise and c=0 stay/fall. Exact-weight and canonical
legality follow by b=c+H-Hnext. Randomized local
single-site ±1 moves are admitted only when the two adjacent
b remain binary, so no relaxed witness is optimized.
Collision objective = number of pairs of equal cyclic
length-13 b-factors. Retain best witness, root CRT d=3
with guard d+1, exact factor count, \(C_q\), full-D residue,
and existence/nonexistence of candidate x in [M/4,M/2].

**Limits:** only row (306,485); seed 20261313; up to
10 restarts × 25,000 legal/illegal local proposals plus
500 initial random H paths, ≤300,000 proposals total; stop
early on zero. No package installation, networks, other
models or paid calls. Failure to reach zero is algorithmic
nonattainment only, not proof no legal h=2 word exists.
Preserve exact best witness and code.


## Execution B/C results — bounded probes completed

**Environment:** CPython 3.13.5; stdlib only, local container; no
installation, API/LLM calls, network work or repository program mutation.
Both runs were executed after their corresponding GitHub prerecords.
The exact height-two witness is independently checked by
[verify_h2.py](verify_h2.py), independently of the random generator.

### B — fixed-weight cyclic-factor search

Random seed 13132026. For each row: 200 uniformly shuffled exact-weight
binary baselines; at most five annealing restarts of 25,000 pair swaps.
The runs stopped on zero collisions (unordered pairs of equal
cyclic length-s factors).

| Row (u,n) | s=ceil(1.75 ln u) | baseline min/median | perfect samples / 200 | proposals before zero | max canonical H | TRA s_(Hmax) | factor count at both depths | CRT / x |
|---|---:|---|---:|---:|---:|---:|---|---|
| (41,65) | 7 | 0 / 6 | 6 | 39 | 2 | 9 | 41 / 41 | r=19 mod 36; x=235 |
| (306,485) | 11 | 10 / 29 | 0 | 5666 | 8 | 16 | 306 / 306 | r=1135 mod 1296; x=19279 |

The row-41 canonical exponent word (1/2 digits) is
11122211112222112122221212212221211222122.
Its M≈867.139528; rho mod D =173993552802049000≠0.
Both finite endpoints are nonintegral. The initial 306 witness
had height 8; experiment C below gives the stronger height-two
witness on the same row. These finite examples do not satisfy
the established K=2^71 large-cycle basin.

### C — height-two *actual legal* grammar realization

Seed 20261313; 500 random return-feasible legal H paths; then
at most 10 restarts × 25,000 single-site ±1 proposals preserving
H∈{0,1,2}, H_0=H_u=0 and binary b=c+H-Hnext. The 500 samples
had minimum collision count zero, median 14. First annealing chain
reached zero after 496 proposals, of which 107 were legal and
89 accepted; unused budget was not executed.

Exact certificate on row (u,n,k)=(306,485,179):
- a=Q=C=R=1 and D_*=D, with D=2^485−3^306>0;
  determinant primality not assumed.
- Binary b=e−1 is the 306-bit integer
  0x55eada939ba979cd7caa9cad77ad1d2b9eaabf44dbae8d7353cb66ce7e2f1cdb1b4d765ae57f
  left-zero-padded to 306 bits; SHA-256 of the
  literal bit string: be7b7015adebf89eacef9a0e3f4c3579bb6d1c152b9f2bba75ae2985be43f627.
- Exact canonical heights H_t=floor(179t/306)−sum_(i<t)b_i
  obey H_0=H_u=0 and 0≤H_t≤2, with 124 height-two sites,
  C_q=138. The genuine R4 factor depth at h=2 is s_h=13:
  3^12 D < 8 rho_mech ≤3^13 D.
  All 306 cyclic length-13 binary **past** factors are distinct.
- A guarded three-forward/four-backward CRT cylinder gives
  x≡15 (mod 16), x≡1 (mod 81), or x≡1135 (mod 1296).
  With M≈72058.065109, choose x=19279 ∈[M/4,M/2].
  The retained seven local odd integer states for times −3,...,3
  are (45697,34273,25705,19279,28919,43379,65069).
  They are positive, distinct, prime to 3 and satisfy all
  seven same-word phase-indexed TRA root ceilings.
- Exact endpoint FAILURE: rho(e) modulo D is
  52724811582941429045029799108489889058715103433440498903976927180541416868820647266932827408612419434792149690664510067662117088544178163451791.

The [exact stdlib verifier](verify_h2.py) recomputes all claims
directly from the encoded bit string (without stochastic search),
including nonzero full endpoint, canonical legality, exact language
depth, physical common root, local integrality and imported caps.

### Reproduction and method boundary

B sampled shuffled fixed-count strings, minimizing
the sum over window values v of choose(count(v),2).
Adjacent-stage proposals swapped two opposite-valued bits;
temperature T=max(0.2,2(1−j/25000)^2), with Metropolis
acceptance exp(−delta/T); rotate at the maximum of
u·prefix_count−k·t.
C dynamically sampled paths reaching H_u=0 with height in
{0,1,2}, and proposed random interior H_t±1 only when
the adjacent b remained binary, with
T=max(0.2,2.5(1−j/25000)^2).
The finite certificate itself does not rely on reproducing
the random optimization. The experiment proves **one**
height-two word can realize the strongest row-306 factor
separation and same-root local integer cylinders, not a
positive integer cycle or an asymptotic height-two family.
KITE13's h=2 language-growth capacity panel is a prior;
this is one faithful legal representative, not a competing
general entropy theorem.
