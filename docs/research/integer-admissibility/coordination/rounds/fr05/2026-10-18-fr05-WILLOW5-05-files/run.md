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


## Executed outcome — fixed eight-row exact-rational check

**2026-10-18 PDT.** The preregistered Python 3 standard-library Fraction/binomial evaluation executed in its full eight-row domain only; no trajectory census, extended search, randomness, external service, installation or Lean checks. A separately transcribed algebraic substitution on the identical eight rows agreed. This remains an author's arithmetic check, **not** independent semantic review.

| Selected \(\ell\) | \(C_\ell\) (FR04-C9) | \(B_{\ell,3}+B_{\ell,4}\) | \(D_{\ell,5}^{54}\) | \(\mu_{\ell,5}\) |
|---:|---:|---:|---:|---:|
|27|8732286107/2176|6166125/8|928752405/16|55|
|28|21382912431/4352|13904485/16|323119479/16|55|
|29|22132374465/4352|15431335/16|12371139/2|57|
|30|22377427527/4352|8451375/8|26289395/16|59|
|31|22547880883/4352|9161647/8|2950673/8|60|
|32|354784801/68|10069015/8|263109/4|62|
|33|22860385661/4352|5465075/4|435897/64|64|
|34|23011265489/4352|93728565/64|0|65|

Each long branch has \(55/\mu_{\ell,5}>1/2\), as preregistered. A large \(D^{54}\) on 27–29 makes that particular long-branch *lower certificate* fail; it does not establish that actual sources are absent.

| \(\ell\) | Direct strict matching lower | Long-packet strict matching lower | Best strict lower; at least pairs |
|---:|---:|---:|---:|
|27|2111273803/4352|−1359178218111/47872|>485127; 485128 pairs|
|28|7713239903/8704|−867905106363/95744|>886171; 886172 pairs|
|29|8047398737/8704|−1001786080375/496128|>924563; 924564 pairs|
|30|7892226919/8704|121494106029/513536|>906735; 906736 pairs|
|31|7676292307/8704|22196015641/26112|>881926; 881927 pairs|
|32|229407203/272|8138499623/8432|>965192; 965193 pairs|
|33|7026731453/8704|8360902809/8704|>960581; 960582 pairs|
|34|6750070461/8704|105589276569/113152|>933163; 933164 pairs|

**Registered positive outcome:** On every *alternative* actually selected length \(28\le\ell\le34\), a whole actual H8 matching with \(Q_a,Q_b\ge5\), original span \(<90000\) and later canonical weight **strictly above 870510** follows *conditional on all paper source gates*; the minimum of the seven optimal displayed per-length lower bounds is the \(\ell=31\) direct value \(7676292307/8704>881926\). At \(\ell=27\), neither certificate exceeds 870510. All source/matching bounds are conditional necessities, **not** a capacity upper or exclusion.

**Source check:** The \(T_\ell\) inputs were compared with the adopted [FR03-results](../../fr03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md#fr03-r3), read blob \`d8d37cefd34418db592c8c6b9101618cac0e3e46\`, specifically FR03-R3.6 for 27–34 and zero for 35 onward. The height-weight/unique complete-word code source rule is independently proposed in ASPEN5-A3, but the *new combined C9/long-packet transfer* awaits separate independent semantic review. Detailed proof and capacity distinction are in WILLOW5/05.
