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
