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
