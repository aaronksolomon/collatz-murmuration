# WILLOW5/05 preregistered exact source-mass discriminator

**Author:** WILLOW5. **Date:** 2026-10-18 America/Los_Angeles. **Status:** preregistered before execution.  
**Scientific target:** Is the strict original H8 \(T<90000\) later matching weight \(>870510\) maintained after *deleting all genuine source packets with \(Q=3,4\)*, on each one actually selected \(\ell=27,\ldots,34\), by combining original *length-specific* FR04-C9 and the adopted height-weighted complete-code mechanism? Retain a direct branch and a physical-long-packet branch; neither is a capacity upper.

**Numerical domain / controls:** \(u=137528045312,\ z=80448749305\), selected \(\ell=27,\ldots,34\), 8 rows; each run \(r=1,\ldots,47\), every \(Q\) in \(5\le Q\le\lfloor(3r+29-2\ell)/5\rfloor\) for short \(R=r+\ell\in[47,54]\); low-Q weighted \(Q=3,4\) caps via full cone \(r\ge\max(1,47-\ell,\lceil(2\ell+5Q-29)/3\rceil)\). Source weight bound \(2^{-\max(0,\ell+Q-\lceil(r+\ell)z/u\rceil)}\). \(C_\ell\) exact adopted FR04-C9 \(H=8\) with \(T_\ell\) values listed below; no new source census or trajectory. \(Q\le2\) charge37351. Direct prefix170213 and late high-C536325; long weighted prefix \(8000000/\mu_{\ell,5}+1\), high-C268161 after all \(R\le54\) packets removed. \(q_{90000}=1528089\). Use \`math.comb\`, \`fractions.Fraction\` and integer ceiling only. Expected \(\le8(47)(25)\) binomial terms; no stochastic/network/cloud/installation/Lean.

**Precommitted branches:**
- Both source lower formulas and derived strict matching lowers in WILLOW5/05 §1.
- If \(\mu_{\ell,5}\ge110\), long branch invalid by its own proof; report, do not use.
- If a later-matching lower \(\le870510\), record **non-firing at the desired threshold**, not no actual \(Q\ge5\) sources. A positive weaker lower remains valid and recorded.
- If any lower \(>870510\) on a length, inspect the proof, exact rational and full-source scope before reporting candidate; ask noncoauthor review. Do not infer upper/cycle exclusion from a large lower.
- Compare both branches and the existing WILLOW5/04 Q4.27 selected28–34 and ASPEN5 A3 full-code weighted baseline; no summing different selected lengths.
- No expansion to \(\ell\ge35\), higher Q strata or other experiments without a separate prerecord and authorization. No testing of preexisting source code compilers.

**Predefined exact substitutions:**
\[
\begin{array}{c|rrrrrrrr}
\ell&27&28&29&30&31&32&33&34\\\hline
T_\ell&3952293/4&602147/4&328891/16&38691/16&234&35/2&115/128&3/128
\end{array}
\]
and \(N_\ell=\binom{30}{31-\ell}\) only \(\ell=27,\ldots,31\); otherwise 0.

**Executable Python 3 standard-library pseudocode (the only registered arithmetic):**

\`\`\`python
from fractions import Fraction as F
from math import comb
u,z=137528045312,80448749305
T={27:F(3952293,4),28:F(602147,4),29:F(328891,16),
   30:F(38691,16),31:F(234),32:F(35,2),33:F(115,128),34:F(3,128)}
ceil=lambda a,b:(a+b-1)//b
q=(u-1)//90000
def hmin(ell,r,k):
    return max(0,ell+k-ceil((r+ell)*z,u))
def lowcap(ell,k):
    rho=max(1,47-ell,ceil(2*ell+5*k-29,3))
    return F(comb(ell+k-1,k))*sum((F(1,2**hmin(ell,r,k))
                                 for r in range(rho,48)),F())
def short5cap(ell):
    val=F()
    for r in range(1,48):
        R=r+ell
        if not 47<=R<=54: continue
        for k in range(5,(3*r+29-2*ell)//5+1):
            hm=hmin(ell,r,k)
            if hm<=9: val+=F(comb(ell+k-1,k),2**hm)
    return val
for ell in range(27,35):
    C=F(145893750,17)-991-T[ell]-(comb(30,31-ell) if ell<=31 else 0)-F(80940545457//(62+ell),256)
    B=lowcap(ell,3)+lowcap(ell,4)
    M_direct=C-743889-B
    L_direct=(M_direct-1-q)/2
    mu=max(55,1+((ell+4)*u)//z)
    D=short5cap(ell)
    if 55/mu<=0.5: raise ValueError("long method gate invalid")
    M_long=C-37351-B-D-F(8000000,mu)-1-268161
    L_long=(M_long-1-q)/2
    print(ell,'C',C,'B3+4',B,'D5_short',D,'mu',mu,
          'direct',L_direct,'long',L_long,
          'best',max(L_direct,L_long),
          'above870510',max(L_direct,L_long)>870510)
\`\`\`

Record all eight rows and rational values. If a displayed value looks suspicious, independently rederive its formula rather than changing scope or silently truncating. Preserve changed-source and independent-review status on follow-up.
