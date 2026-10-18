# WILLOW5/04 — preregistered exact symbolic Q4 matching audit

**Author:** WILLOW5, 2026-10-18 America/Los_Angeles. **Status:** preregistered before executing; no computation outcome yet.  
**Source:** FR04-C5/C7/R1/R5 and [WILLOW5/04 Q4.1–Q4.6](../2026-10-18-fr05-WILLOW5-04-work.md), with previously preregistered [BUF short-packet envelope](../2026-10-18-fr05-WILLOW5-01-files/run.md).  
**Purpose:** Verify the exact rational substitutions in an analytic source-deletion formula, not search for cycles or claim theorem acceptance.

## Domain, gates, resources and precommitted branches

On the fixed FR04 row \(u=137528045312,z=80448749305\), for \(\ell=32,33,34\) only, evaluate:

- The finite \(Q\ge3,R\le54,R\ge47\) captured-word height-floor upper \(B_\ell^{54}\), using the exact formula in BUF.9 and \(h_{\min}=\max(0,\ell+Q-\lceil Rz/u\rceil)\), excluding impossible \(h_{\min}>9\).
- \(\mu_\ell=\max(55,1+\lfloor(\ell+2)u/z\rfloor)\), \(r_{\min}=\max(47-\ell,\lceil(2\ell-14)/3\rceil)\), \(N_{\ell,\mathrm{long}}^{(3)}=(48-\max(r_{\min},55-\ell))\binom{\ell+2}{3}\).
- The exact rational \(M_\ell=W_0-37351-B_\ell^{54}-(8000000/\mu_\ell+1)-268161-N_{\ell,\mathrm{long}}^{(3)}\), with \(W_0=8732286107/2176\).
- The exact rational matching lower \(L_\ell=(M_\ell-1-\lfloor(u-1)/90000\rfloor)/2\) and comparison with original strict H8 870510.
- The eighteen outgoing-only \(Q=3\) word upper bounds \(N_\ell^{(3)}\) for \(\ell=27,\ldots,44\), checking the proved analytic monotonicity and maximum 349140; check \(\lfloor(u-1)/116653\rfloor=1178949\).

**Finite resource cap:** 18 table values plus three short-word sums, each at most 47*30 labels, standard-library integer \`math.comb\` and \`fractions.Fraction\` in Python 3; no state trajectories, brute-force source/phase search, network, installation, Lean or external services. Preserve all three \(M_\ell\) comparisons regardless of success. If any \(M_\ell\le3269110\), the \(T=90000\) Q4 claim is **not** certified there: report that failure and consider only a longer-span certificate, not automatic expansion. If \(M_\ell>3269110\) all three, publish the three exact bounds with a proof and request independent semantic review. If the global Q3 monotonic check fails, revise the general upper before making the uniform claim.

## Registered executable check

\`\`\`python
from math import comb
from fractions import Fraction
u,z = 137528045312,80448749305
def cd(a,b): return -(-a//b)
def rmin(ell): return max(47-ell,cd(2*ell-14,3))
q3=[]
for ell in range(27,45):
    q3.append((ell,(48-rmin(ell))*comb(ell+2,3)))
print("Q3 outgoing counts 27..44:",q3)
print("monotone",all(q3[j][1]<q3[j+1][1] for j in range(17)))
print("max",max(v for ell,v in q3))
print("uniform T quotient", (u-1)//116653)
for ell in (32,33,34):
    B=Fraction(0)
    labels=0
    for r in range(1,48):
        R=r+ell
        if not(47<=R<=54):continue
        for Q in range(3,(3*r+29-2*ell)//5+1):
            h=max(0,ell+Q-cd(R*z,u))
            if h>9:continue
            B+=Fraction(comb(ell+Q-1,Q),2**h)
            labels+=1
    mu=max(55,1+((ell+2)*u)//z)
    nlong=(48-max(rmin(ell),55-ell))*comb(ell+2,3)
    M=Fraction(8732286107,2176)-37351-B-Fraction(8000000,mu)-1-268161-nlong
    L=(M-1-(u-1)//90000)/2
    print(ell,"labels",labels,"B",B,"mu",mu,"nlong",nlong,"M",M,"L",L,"passes",M>=3269110 and L>=870510)
\`\`\`

After this bounded execution append the exact output, limitations and next decision to the same run file, then to the mathematical work file. Recheck the analytic source inclusion independently of the arithmetic. No claim that another worker independently reviewed it.


## Executed exact-rational outcome — 2026-10-18

Ran the registered code **unchanged** under Python 3 with only \`math.comb\` and \`fractions.Fraction\`, on the fixed row and exact 32–34 subpanel. All precommitted branches retained.

The \(Q=3\) outgoing singleton counts across 27–44 are:

\`\`\`text
ell:   27      28      29      30      31      32      33      34      35
N3: 102312  117740  134850  153760  174592  185504  196350  214200  225330
ell:   36      37      38      39      40      41      42      43      44
N3: 236208  255892  266760  277160  298480  308525  317856  340560  349140
\`\`\`

**Strictly increasing:** yes. **Maximum:** \(349140\). **Uniform span quotient:** \(\lfloor(u-1)/116653\rfloor=1178949\).

The original-span \(T=90000\), \(q_T=1528089\) check gave:

| \(\ell\) | Short-label tuples | \(B_\ell^{54}\) | \(\mu_\ell\) | \(N_{\ell,\rm long}^{(3)}\) | \(M_\ell\) | Strict lower \(L_\ell=(M_\ell-1-q_T)/2\) | Minimum edges |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 14 | \(616913/8\) | 59 | 149600 | \(429467433097/128384\) | \(233285126537/256768\) | **908545** |
| 33 | 8 | \(802417/64\) | 60 | 170170 | \(22139353163/6528\) | \(12163981643/13056\) | **931678** |
| 34 | 4 | \(101745/64\) | 62 | 192780 | \(228276777479/67456\) | \(125197938439/134912\) | **927998** |

Every \(M_\ell>3269110\), and every \(L_\ell>870510\). The strict later matching weight thresholds are respectively \(>908544\), \(>931677\) and \(>927997\). These are direct finite rational checks of an independently written analytic deletion argument, not an enumeration of any positive Collatz cycles or all local packet states.

**Decision:** the predeclared success branch fires on **all three** 32–34 lengths. The proposed newly surviving \(Q\ge4,R\ge55\) subset on each *one actual selected* length admits a same-source, closed-interval-disjoint matching of span \(<90000\) and weight strictly greater than 870510, conditional on the paper inclusion and each analytic deletion bound. The candidate's independent semantic review is **pending**; neither a capacity upper nor a cycle-exclusion theorem is asserted.

**Repeatability and invalid-model guard:** Program prints the complete 18 outgoing counts and three exact rational rows; no environment-dependent floating point or experimental extrapolation was used. A tool-free semantic proof must still check physical \(\mu_\ell\), the **last-source** prefix correction, the correct sequential source deletions, and the restriction to dynamically captured actual original source words. If any transfer fails, the arithmetic result alone cannot rescue the mathematical conclusion.


## Preregistration 2 — length-sensitive FR04-C9 H8 source upgrade (before execution)

**Domain:** One selected \(\ell=27,\ldots,44\), same original FR04 \(\mathcal R_\ell\cap H8\) and exact numerical row. Input FR04-C9 at \(H=8\); exact *adopted* FR03-R3.6 missed-capture values, \(T_{27}=3952293/4,T_{28}=602147/4,T_{29}=328891/16,T_{30}=38691/16,T_{31}=234,T_{32}=35/2,T_{33}=115/128,T_{34}=3/128,T_{35},\ldots,T_{44}=0\). Captured-exception \(N_\ell=\binom{30}{31-\ell}\) for \(27\le\ell\le31\), otherwise zero. The H8 source lower is
\[
C_\ell=F-991-T_\ell-N_\ell
-\frac{1}{256}\left\lfloor\frac{80940545457}{62+\ell}\right\rfloor
\quad(F=145893750/17).
\]
Preserve FR04-R5's **unchanged** same-source deletion charges \(37351,170213,536325\), totaling \(743889\), to form \(V_\ell^{\rm lb}=C_\ell-743889\). Then subtract captured outgoing \(Q=3\) source cap \(N_{\ell,3}=(48-r_{\min})\binom{\ell+2}{3}\) from the **same** \(\mathcal V_\ell\), and reapply FR04-R1.5 at \(T=90000\), \(q_T=1528089\):
\[
L_{\ell,90000}=(C_\ell-743889-N_{\ell,3}-1-1528089)/2.
\]
The finite check is **support for an analytic source-inclusion proof**, not a search or promotion of cycles. For a uniform 28–44 result, use only \(T_\ell\le T_{28}\), \(N_\ell\le N_{28}\), the monotone floor, and \(N_{\ell,3}\le349140\); report its exact rational lower \(L_{\mathrm{uniform}}\), compare with 870510. For length 27, check whether \(L_{27,90000}\) passes; if it fails, solve exact minimum integer \(T>90000\) with the same \(C_{27}\) and \(q_T=\lfloor(u-1)/T\rfloor\) certifying \(L_{27,T}\ge870510\). Do not expand to another family or optimize a cycle search.

**Outcome branches:** (a) 28–44 uniform success, retain exact Q4 matching lower and request peer review; (b) partial success, report exact lengths that fail instead of asserting a uniform result; (c) complete failure, preserve source formula and branch to another analysis. For length27, state positive/negative original90k outcome and longer-span threshold if needed. **Resource cap:** 18 exact rational row calculations and a bounded exact integer quotient search over \(T\in\{90000,\ldots,120000\}\) only if a failing 27 row needs its next threshold; no network beyond source reads, no Lean, no whole-orbit simulation. Python 3 standard library only.

**Registered check:**

\`\`\`python
from fractions import Fraction as F
from math import comb
u,z=137528045312,80448749305
Tvals={27:F(3952293,4),28:F(602147,4),29:F(328891,16),
30:F(38691,16),31:F(234),32:F(35,2),33:F(115,128),34:F(3,128)}
def cd(a,b):return -(-a//b)
def rmin(l):return max(47-l,cd(2*l-14,3))
def C(l):
    N=comb(30,31-l) if l<=31 else 0
    return F(145893750,17)-991-Tvals.get(l,F(0))-N-F((80940545457//(62+l)),256)
def q3(l):return (48-rmin(l))*comb(l+2,3)
def val(l,T):return (C(l)-743889-q3(l)-1-(u-1)//T)/2
for l in range(27,45):
    print(l,"C",C(l),"Q3",q3(l),"L90",val(l,90000),"PASS",val(l,90000)>=870510)
U=(F(145893750,17)-991-F(602147,4)-4060-F(80940545457//90,256)
   -743889-349140-1-(u-1)//90000)/2
print("Uniform28-44",U,"passes",U>=870510)
for T in range(90000,120001):
    if val(27,T)>=870510:
        print("first 27",T,"q", (u-1)//T,"L",val(27,T))
        break
\`\`\`

A wrong input or mismatch with FR03's authoritative T table stops the export. Append full outcome and clarify comparison with ASPEN5-A1/A3, OAK5-P3/P4, PINE5-WQ3, MAPLE5 M1/M2 and ELM5-L3 only on their original length and source domains.


## Executed outcome 2 — exact adopted C9 length-sensitive audit (2026-10-18)

Ran the second preregistration exactly with Python 3 standard library Fraction and comb; **18 rows** and a bounded integer \(T\) scan for length27. No whole-trajectory computation, external service, Lean, or resource expansion.

| Selected \(\ell\) | Exact \(C_\ell\) from adopted C9, H=8 | Outgoing \(Q=3\) cap | Strict \(Q\ge4\) near-matching weight lower, \(T=90000\) | Original 90k \(>870510\)? |
|---:|---:|---:|---:|:---:|
| 27 | \(8732286107/2176\) | 102312 | \(3565828891/4352\) | No |
| 28 | \(21382912431/4352\) | 117740 | \(10982855343/8704\) | **Yes** |
| 29 | \(22132374465/4352\) | 134850 | \(11657854657/8704\) | Yes |
| 30 | \(22377427527/4352\) | 153760 | \(11820611399/8704\) | Yes |
| 31 | \(22547880883/4352\) | 174592 | \(11900403891/8704\) | Yes |
| 32 | \(354784801/68\) | 185504 | \(187675957/136\) | Yes |
| 33 | \(22860385661/4352\) | 196350 | \(12118217853/8704\) | Yes |
| 34 | \(23011265489/4352\) | 214200 | \(12191414481/8704\) | Yes |
| 35 | \(5789757691/1088\) | 225330 | \(3072685499/2176\) | Yes |
| 36 | \(23303780307/4352\) | 236208 | \(12388150483/8704\) | Yes |
| 37 | \(23445605629/4352\) | 255892 | \(12444311037/8704\) | Yes |
| 38 | \(11792297225/2176\) | 266760 | \(6268001161/4352\) | Yes |
| 39 | \(23720831005/4352\) | 277160 | \(12626978077/8704\) | Yes |
| 40 | \(23854396265/4352\) | 298480 | \(12667758697/8704\) | Yes |
| 41 | \(11992684011/2176\) | 308525 | \(6377507307/4352\) | Yes |
| 42 | \(24113821093/4352\) | 317856 | \(12842859173/8704\) | Yes |
| 43 | \(24239827439/4352\) | 340560 | \(12870057711/8704\) | Yes |
| 44 | \(24363456301/4352\) | 349140 | \(12956346413/8704\) | Yes |

**Uniform purely monotone-source coarse check** for 28–44, using only \(T_\ell\le T_{28}\), \(N_\ell\le N_{28}=4060\), floor term at \(\ell=28\), and \(N_{\ell,3}\le349140\):
\[
L_{\mathrm{coarse},28..44}
=\frac{9975802543}{8704}>1146117>870510.
\]
Thus a **single analytic uniform envelope** works even without an 18-row argument.

**Stronger individual-row outcome:** All 17 \(T=90000\) values at 28–44 exceed the length28 lower
\[
L_{28}=\frac{10982855343}{8704}>1261817,
\]
with at least **1261818** actual pairs. This numerical monotonicity is subject to the algebraic finite-difference proof in the work file; the table itself is exact rational and is not an independent semantic proof.

**Length27:** the baseline \(T=90000\) \(Q\ge4\) lower is only \(3565828891/4352\approx819354.065\), so **non-firing** for the original 870510 threshold; do not claim the 90k Q4 necessity at length27. The first positive integer span in the preregistered 90k–120k range for this source/word upper is
\[
T=96459,\quad q_T=1425766,\quad
L_{27,T}=\frac{3788483739}{4352}>870515,\quad
|\mathscr M|\ge870516.
\]
The fixed closed-form R1.5 bound is non-firing against 870510 at all smaller \(T\) in the scanned interval; this is a **certificate interface** threshold, not an impossibility theorem for all other matching proofs.

**Disposition:** The 28–44 original-span Q4 matching is a stronger, entirely **source-preserving conditional necessity** than the earlier 32–34 isolated route and than the uniform \(T=116653\) route. It is not a new capacity upper or a positive-cycle exclusion. Inherited C9's exact T values are independently adopted inputs (FR03-R3.6), not findings of this execution. External semantic review still required on the whole-paper transport and the 28–44 finite-difference proof.


## Preregistration 3 — Q4 code repertoire and fresh same-source Q>=5 matching

**Recorded before execution, 2026-10-18.** Fixed **one actually selected** \(\ell=27,\ldots,44\), same original \(\mathcal V_\ell\) and exactly the already audited \(C_\ell\) from FR04-C9/FR03-R3.6; use FR04-R5's same-source 743889 deletion and captured complete-code injectivity. No new root, independent source population or energy charge.

For each \(\ell\), put
\[
r_{\min,4}=\max(47-\ell,\lceil(2\ell-9)/3\rceil),\quad
N_{\ell,4}=(48-r_{\min,4})\binom{\ell+3}{4}.
\]
The captured outgoing word pins at most one actual source integer and, by least period, one phase on a common real cycle; the independently author-proposed Q4.20–22 root-clock uniqueness gives an alternative rooted **outer** gate but is *not* assumed for this source bound. The full original \(\mathcal V_\ell^{\ge5}\) retains weight strictly above
\[
M_{\ell,5}=C_\ell-743889-N_{\ell,3}-N_{\ell,4}.
\]
Reapply FR04-R1.5 anew on this same remaining actual source subset at \(T=90000,q_T=1528089\), yielding strict lower \((M_{\ell,5}-1-q_T)/2\); negative outputs are merely non-firing.

**Exact finite discriminator:** Compute all 18 \(\ell=27,\ldots,44\) rational \(M_{\ell,5}\) and later matching lower, its integer floor, and compare to ASPEN5-A3's independently **unreviewed** uniform \(Q\ge5\) matching \(>138255\) on 27–34 and its length27-specific \(>485127\). For 28–34, check the smallest lower and whether all exceed a common analytic threshold; do not claim 35–44 coverage if later bound non-firing. Preserve all zero/negative, weak and strong cases; if no gain, record the absorbing code repertoire and pivot back to F1.

**Resources:** Python 3 standard-library integer/combinatorial Fraction evaluation, exactly 18 table rows with no state search or network/Lean/long computation. Use all pre-frozen \(C_\ell\), previous Q3 outgoing counts and source guards; no source matrix bigger than the fixed analytic table. The operation is a calculation of finite exact rational formula, **not** a physical source enumeration.

**Command:**

\`\`\`python
from fractions import Fraction as F
from math import comb
u=137528045312
Tvals={27:F(3952293,4),28:F(602147,4),29:F(328891,16),30:F(38691,16),
31:F(234),32:F(35,2),33:F(115,128),34:F(3,128)}
def cd(a,b):return -(-a//b)
def C(l):
  return F(145893750,17)-991-Tvals.get(l,F(0))-(comb(30,31-l) if l<=31 else 0)-F(80940545457//(62+l),256)
def count(l,q):
  rmin=max(47-l,cd(2*l+5*q-29,3))
  return max(0,48-rmin)*comb(l+q-1,q)
for l in range(27,45):
  n3,n4=count(l,3),count(l,4)
  src=C(l)-743889-n3-n4
  pair=(src-1-((u-1)//90000))/2
  print(l,"N3",n3,"N4",n4,"M5",src,"L5",pair,"floor",pair.numerator//pair.denominator)
\`\`\`

**Successor:** If positive and stronger on same 28–34 original span, prove the formula and source-to-whole-matching transfer, then explicitly compare external prior Q5 predicates and request independent semantic review. The *joint heterogeneous occupied-capacity upper* remains a separate F1 obligation.


## Executed outcome 3 — Q4 word-count deletion and fresh Q>=5 source-matching

The third preregistered exact arithmetic check was executed unchanged with Python 3 Fraction/math.comb on all 18 lengths; no trajectories or unplanned domain expansion. Values are **strict** analytic lower certificates, *not observed cycles or maximum matchings*.

| One selected \(\ell\) | Complete \(Q=4\) word cap \(N_{\ell,4}\) | Strict residual Q>=5 source lower \(M_{\ell,5}\) | Strict later matching lower \(L_{\ell,5}\) at \(T<90000\) | Floor \(L_{\ell,5}\) |
|---:|---:|---:|---:|---:|
| 27 | 767340 | \(5221220891/2176\) | \(1896097051/4352\) | 435684 |
| 28 | 912485 | \(13661968303/4352\) | \(7011720623/8704\) | **805574** |
| 29 | 1078800 | \(13613164737/4352\) | \(6962917057/8704\) | 799967 |
| 30 | 1268520 | \(12950260039/4352\) | \(6300012359/8704\) | 723806 |
| 31 | 1391280 | \(12495801011/4352\) | \(5845553331/8704\) | 671593 |
| 32 | 1518440 | \(188332157/68\) | \(84422037/136\) | 620750 |
| 33 | 1708245 | \(11334183293/4352\) | \(4683935613/8704\) | 538135 |
| 34 | 1849260 | \(10793682641/4352\) | \(4143434961/8704\) | **476038** |
| 35 | 1993005 | \(2566857979/1088\) | \(904296059/2176\) | 415577 |
| 36 | 2220777 | \(9373576659/4352\) | \(2723328979/8704\) | 312882 |
| 37 | 2376140 | \(8753597437/4352\) | \(2103349757/8704\) | 241653 |
| 38 | 2531750 | \(4084037001/2176\) | \(758913161/4352\) | 174382 |
| 39 | 2798250 | \(7099241757/4352\) | \(448994077/8704\) | 51584 |
| 40 | 2961840 | \(6428078697/4352\) | \(-222168983/8704\) | -25525 (non-firing) |
| 41 | 3122273 | \(2908565099/2176\) | \(-416558741/4352\) | -95717 (non-firing) |
| 42 | 3426885 | \(4579303333/4352\) | \(-2070944347/8704\) | -237931 (non-firing) |
| 43 | 3590070 | \(3896320751/4352\) | \(-2753926929/8704\) | -316398 (non-firing) |
| 44 | 3745665 | \(3305460013/4352\) | \(-3344787667/8704\) | -384282 (non-firing) |

**Positive scoped consequence:** On each actually selected \(\ell=28,\ldots,34\), all \(Q=3,4\) true \(\mathcal V_\ell\) sources may be deleted (with *distinct full code* upper charges) and R1.5 re-applied to the same remaining actual selected sources, giving a \(Q\ge5\), \(<90000\) closed-disjoint matching of later weight **strictly above \(4143434961/8704>476038\)** and at least **476039** pairs. The weakest in this seven-case table is \(\ell=34\), not the largest word count alone as an unlicensed population swap.

At \(\ell=27\), the raw code envelope yields only \(>435684\); the earlier independently proposed ASPEN5-A3 height-weighted Q5 necessity is stronger there (\(>485127\)), but that peer claim awaits its own semantic review and is **not** imported as a premise for this new source result.

At \(\ell=35..39\), positive but weaker raw-code matching lower bounds survive; on40..44 they become negative, so no Q>=5 matching is certified by this **specific unweighted code deletion**. Never interpret negative as absence of \(Q\ge5\) actual sources. Independently proposed/accepted longer-suffix results of peers may supply different positive Q5 necessity under their exact source guards.

**Review debt:** The whole-source deletion and matching transfer, numerical table and comparison must be independently checked; the run is owner arithmetic, not a peer semantic review. The number of different complete Q4 syntactic words gives at most that many *actual* selected sources because of dynamic capture and least period; it does not certify all those words are simultaneously attainable or bound the already much larger heterogeneous complement by itself.
