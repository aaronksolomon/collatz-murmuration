# FR03 — physical source capture, common heads, and reset-path interfaces

Date: 2026-10-09 (America/Los_Angeles). Text revision: F-I reduced core r3 (peer-requested clarification-only successor; exact new text review target).
**Status: PROPOSED successor FR-local result text; not adopted and not canonical.**
Owner: MAPLE03, immutable claim `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`.

This is the proof-bearing reduced-core successor for the [MAPLE03/19 final peer-uptake proposal](../../2026-10-09-fr03-MAPLE03-19-prop.md), with the [full disposition inventory](../../2026-10-09-fr03-MAPLE03-16-prop.md) and [r2 proposal](../../2026-10-09-fr03-MAPLE03-18-prop.md) preserved. FR03-R1–R9 remain provisional FR-local result IDs. The independently audited ℓ=29 high-Q finite certificate (former draft R10) is **supporting** and not a named promoted FR result. Exact peer audits of the earlier /16 r1 text (ELM03/26, PINE03/22, ASH03/31) accept the mathematical content in their assigned scopes but identify three local clarity repairs now made here. The underlying mathematical formulas, original ARR population, result domains and numerical bounds are unchanged. R2/R3's PINE-origin repaired capacity export and these new exact assembled bytes still require uninvolved delta review; this is NOT adopted or a cycle exclusion.

## Parent and common result context

**Imported proved.** The frozen [FR02 revision-2 results](../../../fr02/2026-10-08-fr02-CPR1-01-files/results/FR02-results.md), blob `35d2b3d7cd865ab9a2922ee7a1b014b87813cfac`, remain authoritative for FR02-C1–C6 and FR02-R1/R5/R6/R10. Those identities are not reassigned. FR02-R6.2 is strengthened below, not rewritten; its narrow-support R6.5 remains a distinct restriction. FR02-R10 retains its separate conditional twelve-pair population. The parent's held R2–R4/R7–R9 are not imported as proved.

Condition throughout on one hypothetical **genuine positive odd integer cycle of least odd period** $u$, with one canonical root $x$, not necessarily the minimum:

~~~math
(n,u,z)=(217976794617,137528045312,80448749305),\quad
n=u+z,\quad \gcd(u,z)=1,\quad
D=2^n-3^u>0,\quad \Lambda=2^n/3^u=1+\delta,
\tag{FR03-C1}
~~~
~~~math
0<\delta<2^{-40},\quad u\log_2\Lambda<1/4,\quad
2^{71}\le\min_tX_t,\quad 2^{71}+3\le x=X_0<2^{75},\quad
\delta x>B_*:=21218888209/10.
\tag{FR03-C2}
~~~

All licensed root intervals, all sixteen S129 **head classes**, and unrestricted positive exponents are retained. Sixteen classes are not sixteen numerical roots. No determinant-primality or minimum-root assumption is added.

~~~math
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad q_t=[tz]_u,\quad
B_t=m_t-L_t,\quad e_t=B_{t+1}-B_t=1+g_t\ge1,
\tag{FR03-C3}
~~~
~~~math
L_0=L_u=0,\quad L_t\ge0,\quad
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=x,\quad
Dx=\sum_{t=0}^{u-1}3^{u-1-t}2^{B_t},
\tag{FR03-C4}
~~~
~~~math
A_t=3^t2^{-B_t}=2^{L_t+q_t/u}\Lambda^{-t/u},\quad
P_t=X_t/A_t-x,\quad w_t=(\Lambda A_t)^{-1},\quad W(S)=\sum_{t\in S}w_t,
\tag{FR03-C5}
~~~
~~~math
P_0=0,\quad P_u=\delta x,\quad
P_{t+1}-P_t=\frac1{3A_t}>0,\quad
W=\frac{3\delta x}{\Lambda},\quad w_t=\frac3\Lambda(P_{t+1}-P_t).
\tag{FR03-C6}
~~~

For $0<t<u$, $A_t>1$: writing $\lambda=\log_2\Lambda$, $q_t\ge1$ and $t\lambda<1/4$ give $\log_2A_t=L_t+(q_t-t\lambda)/u>0$. Thus $0<w_t<1$ and $0<P_t<\delta x$. At the root, $A_0=1$ and $w_0=1/\Lambda<1$. In the periodic lift, $X,L$ are periodic, $B_{t+u}=B_t+n$ and $A_{t+u}=A_t/\Lambda$. At $j=ku+t$, $0<t<u$, use $\Lambda^kA_jx<X_j<\Lambda^{k+1}A_jx$; at $t=0$ impose **$X_j=x$**, not a strict interior tube.

**Imported proved original selection.** Let $\mathcal A_\ell$ be the *one actual ARR10/ARR11-selected* complete-reset population supplied by FR02-R6, not an arbitrary set satisfying its public inequalities. Its original incoming multi-change selection, states, phases, words and weights belong to this same cycle. A selected source has $h=L_s\in\{0,\ldots,9\}$, a maximal $r\in\{1,\ldots,47\}$ consecutive exponent-one run, then a complete positive run of $\ell$ letters $2+d_i$, $d_i\ge0$. Put $Q=\sum d_i$, $R=r+\ell$, $G=\ell+Q$, $E=r+2\ell+Q$. Its next reset $Y=X_{s+R}$ satisfies $Y\equiv3\pmod4$, and

~~~math
2\ell+5Q\le3r+29,\qquad
W(\mathcal A_\ell)>\frac{7781}{5440000}W>
F:=\frac{583575000}{68}=\frac{145893750}{17},\qquad 1\le\ell\le63.
\tag{FR03-C7}
~~~

For an **actual complete** block, FR02-R5 gives
~~~math
Y+1=2\left\lceil\frac{3^R(X_s+1)}{2^{E+1}}\right\rceil,\qquad
w_s=\alpha w_{s+R},\quad \alpha=3^R/2^E.
\tag{FR03-C8}
~~~

These maps do not certify arbitrary inputs. The root is a reset: $e_0=1,L_1=0$ follow from $m_1=1$, while $e_{u-1}=2+L_{u-1}\ge2$. Thus a genuine complete next-reset block starting in $[0,u)$ ends by $u$. At its root endpoint $w_u=1$, so the safe bound is **$w_s\le\min(1,\alpha)$**, not always strict. Every bound below uses one canonical weight resource.

## FR03-R1 — exact physical source cylinders and adaptive capture

**Status: Proved conditional in reviewed PC75-A/RUL2/APR1; assembled export pending review.**

For a positive exponent word $e=(e_0,\ldots,e_{k-1})$, define $S_0=0$, $S_j=\sum_{i<j}e_i$, $E=S_k$, and
~~~math
C_k(e)=\sum_{j=0}^{k-1}3^{k-1-j}2^{S_j},\qquad
2^{S_j}X_j=3^jX_0+C_j.
\tag{FR03-R1.1}
~~~

A first-crossing transcript at precision $H$ records the exponents before the crossing letter and its stopping position $j$, with $S_{j-1}<H\le S_j$. The terminal exponent does not occur in $C_j$, so the transcript fixes $X_0\equiv-3^{-j}C_j\pmod{2^H}$. A complete word with odd terminal fixes one class modulo $2^{E+1}$; if its terminal is an actual next reset it fixes
~~~math
X_0\equiv3^{-k}(3\cdot2^E-C_k(e))\pmod{2^{E+2}}.
\tag{FR03-R1.2}
~~~
This last congruence is sufficient for the specified positive odd finite trajectory ending at $3\pmod4$, not for head, floor, canonical legality or cyclic closure.

**Bound Result.** Set $a=1/u-\log_2\Lambda>3/(4u)$. For nonroot sources of one height and root,
~~~math
X_s\in I_h(x):=(x2^{h+a},x2^{h+1-a}),\qquad
|I_h(x)|<x2^h<2^{h+75}.
\tag{FR03-R1.3}
~~~
Hence one genuinely attained $H_h=h+75$ stopped code at fixed $h,r$ supports at most one actual source on that root. Every actual selected source, including arbitrarily short $\ell$, has a real positive-letter first crossing at
~~~math
H(h,r,\ell)=\min(h+75,r+2\ell),\qquad r<H\le E.
\tag{FR03-R1.4}
~~~
Across all licensed roots, its same code has at most
~~~math
2^{\max(1,h+76-r-2\ell)}
\tag{FR03-R1.5}
~~~
possible integer values; on the conditional strip $x<2^{74}$, at most $2^{\max(0,h+75-r-2\ell)}$. When the actual complete word additionally reaches the **stronger** $H_h=h+75$, its **separate attained $H_h$ stopped code** has at most two possible source integers over all licensed roots (at most one if $x<2^{74}$). The numerical adaptive-code upper in R1.5 can remain larger when $r+2\ell<H_h$: these are different attained code precisions, not a claim of two lifts for that adaptive code. Uniform $H_h$ capture holds at $\ell\ge35$; it cannot be imputed to every shorter word.

**Proof.** Affine composition proves R1.1 and its crossing residue. Reducing R1.2 at every prefix power of two forces the prefix states to be odd; consecutive affine identities give exactly the prescribed valuations, with positivity inherited from $X_0>0$. For R1.3 use $1\le q_s\le u-1$, $0<s/u<1$ and $0<P_s/x<\delta$ in C5. Since $a>0$, $2^{1-a}-2^a<1$. Two distinct equal-code sources would differ by at least $2^{H_h}$, impossible in this interval; least period prevents repeated occurrences of one integer. Root phase zero is separate.

Across all roots the height-$h$ envelope is $(2^{h+71}/\Lambda,2^{h+76}\Lambda)$, of width below $2^{h+76}$ because $32\delta<\Lambda^{-1}$. More than $K=2^{h+76-H}$ points in one class modulo $2^H$ would span at least $K2^H$, proving R1.5 and its smaller-strip analogue. Each positive letter adds at least two, proving actual capture in R1.4, including the last-letter case. At $\ell=35$ the cone gives $r\ge14$ and $E\ge84\ge H_h$; larger lengths only increase this guaranteed total. $\square$

**Discussion.** Candidate lifts are not roots, occupied sources or independent word choices. A fixed integer has one deterministic forward word which must pass its own phase, height, floor and actual R5 tests. At nonroot lifted $j=ku+t$, numerical-root eligibility is the rational interval $(X_j/(\Lambda^{k+1}A_j),X_j/(\Lambda^kA_j))$; at $t=0$ it is the singleton $\{X_j\}$. Intersect on **one** licensed root. This is an outer representation, not an occupied-source bound.

Sources: SPRUCE03/22 PC75-A, /25–26 RUL2, /31 APR1; independent ELM03/13, OAK03/14, ASH03/16 and MAPLE03/14. Exact pins are in the proposal.

## FR03-R2 — phase-conditioned capacity excludes selected lengths 45–63

**Status: Proved conditional in independently reviewed PC75; assembled export pending review.**

In the parameter range used here, the accepted first-crossing inventory is
~~~math
N(L,q)=\sum_{j=\lceil(L-q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1},\qquad N(L,q)=0\ (q<0).
\tag{FR03-R2.1}
~~~
It counts exact preceding positive letters with a terminal saturation symbol, not separately chosen completions. For other parameter ranges use the transcript definition in R1 rather than extending this index convention without proof.

**Bound Result.** For $\ell\ge45$ and viable $r,h$, let $R=r+\ell$, $k=\lfloor Rz/u\rfloor$, $t=[Rz]_u$, $\tau=u-t$, and
~~~math
q_c=\lfloor(3r+29-2\ell)/5\rfloor,\quad
q_- =\min(q_c,h+k-\ell),\quad q_+=\min(q_c,h+k+1-\ell),\quad
N_\pm=N(h+75-r,q_\pm).
\tag{FR03-R2.2}
~~~
Put $b(v)=1-4v/7$ for $0\le v\le1/2$, and $b(v)=13/14-3v/7$ for $1/2\le v\le1$. Then
~~~math
W(\mathcal A_\ell)\le1+B_\ell,\quad
B_\ell=\sum_{r=1}^{47}\sum_{h=0}^{9}2^{-h}
\{b(\tau/u)N_+ +(1-b(\tau/u))N_-\}.
\tag{FR03-R2.3}
~~~
Together with C7 this implies
~~~math
\boxed{1\le\ell_*\le44.}
\tag{FR03-R2.4}
~~~

**Proof.** The same actual reset has exit height $h+C_s-(\ell+Q)\ge0$, where $C_s=\lfloor(q_s+Rz)/u\rfloor$. It equals $k$ below $\tau$ and $k+1$ above, giving excess caps $q_-,q_+$. For fixed $h,r$, R1 injects the union of nested code classes into sources: $m_-\le N_-$ and $m_-+m_+\le N_+$. Actual low-region weights are below $2^{-h}$ and high-region weights below $2^{-h}\beta$, $\beta=2^{-\tau/u}$. Thus weight is at most $2^{-h}[\beta N_++(1-\beta)N_-]$. The non-strict formulation includes empty strata. Convexity of $2^{-v}$ and $1/\sqrt2<5/7$ imply $\beta\le b(\tau/u)$. Since $N_+\ge N_-$, substitution preserves the upper. Root contributes less than one once. At $\ell\ge45$, the cone gives $r\ge21$, so even $H_h\le84$ is reached within at most 32 positive letters, inside the actual run.

Exact substitution into the finite sums gives
~~~math
B_{45}=\frac{125292584731082421473}{15403141074944},\quad
B_{46}=\frac{49363946710860102891}{7701570537472},\quad
F-B_{45}-1=\frac{117247810920811760911}{261853398274048}>0,\quad B_{46}+1<F.
\tag{FR03-R2.5}
~~~
For $\ell\ge47$ use the unsplit upper
~~~math
V_\ell=\sum_{r=1}^{47}\sum_{h=0}^{9}2^{-h}
N\left(h+75-r,\min\{q_c,h+\lceil(r+\ell)z/u\rceil-\ell\}\right),\qquad
V_{47}=1419368893/256<F-1.
\tag{FR03-R2.6}
~~~
Both excess caps are nonincreasing with $\ell$ because $0<z/u<1$, and code inventory is increasing with budget. Thus $V_{\ell+1}\le V_\ell$, with genuine capture throughout $47\le\ell\le63$. C7 contradicts every resulting upper, proving R2.4. $\square$

**Compute Support.** The exact finite comparisons R2.5–6 are supported by committed SPRUCE03/20 `cphase_code.py`/`results.txt` and independent ELM03/13 `pc75_independent.py`/`pc75_independent.log`, pinned in the proposal. This draft reuses the reviewed certificate; no new execution or probabilistic inference is asserted.

**Discussion.** Only the original selected common length is bounded. The exact $\ell=44$ upper $634391158453785979889/61612564299776$ is nonfiring; it does not prove occupancy. Earlier weaker ceilings are absorbed as ceilings, not as distinct proof mechanisms or restrictions on other populations.

## FR03-R3 — compulsory physically captured mass, including length 26

**Status: Proved conditional in CAP27 and the independently audited common TCH26/EX26 source theorem; changed export pending review.**

Define the nonroot actual selected captured set by $E_s\ge h_s+75$ and missed set by $E_s<h_s+75$. A possible selected root is separate. Put
~~~math
M_h(E)=2^{\max(0,h+73-E)},\qquad
h_0(r,\ell,Q)=\max(0,\ell+Q-\lceil(r+\ell)z/u\rceil).
\tag{FR03-R3.1}
~~~

**Bound Result.** For the one original selection,
~~~math
W(\mathcal A_\ell^{miss})\le T_\ell,\quad
T_\ell=\sum_{\substack{1\le r\le47,\ Q\ge0\\2\ell+5Q\le3r+29}}
\binom{\ell+Q-1}{Q}
\sum_{h=h_0}^{9}{\bf1}_{\{E<h+75\}}2^{-h}M_h(E),\quad E=r+2\ell+Q.
\tag{FR03-R3.2}
~~~
An inner sum with $h_0>9$ is zero. Uniformly for $26\le\ell\le44$,
~~~math
W(\mathcal A_\ell^{cap})>F-1-T_\ell
\ge\frac{1406310863}{544}>2585130.
\tag{FR03-R3.3}
~~~
For $27\le\ell\le44$, retain also the weaker closed CAP27 upper:
~~~math
r_0=\max(1,\lceil(2\ell+5Q-29)/3\rceil),\quad H_0=r_0+Q+2\ell-74,\quad
U_\ell=\sum_{Q:H_0\le9}\binom{\ell+Q-1}{Q}(10-\max(0,H_0))2^{-H_0},
\tag{FR03-R3.4}
~~~
~~~math
T_\ell\le U_\ell\le U_{27}=14580805/8,\qquad
W(\mathcal A_\ell^{cap})>919276179/136.
\tag{FR03-R3.5}
~~~

**Proof.** A complete word and next-reset marker pin its source modulo $2^{E+2}$ by R1.2. The same-root height interval has width below $2^{h+75}$, so a fixed word has at most $M_h(E)$ distinct actual source integers. There are $\binom{\ell+Q-1}{Q}$ ordered excess words. Each physical source belongs to exactly one actual $(h,r,Q,\text{word})$ stratum, and its own exit legality forces $h\ge h_0$. Summing these source-count and same-source weight bounds proves R3.2; independent phase and word populations are never multiplied.

For the unrefined closed upper omit $h\ge h_0$. A missed word requires $r\le h+74-2\ell-Q$. For $\ell\ge27$ this is at most 29, so the cap $r\le47$ cannot truncate the sum. At fixed $h,Q$ put $D=h-H_0\ge0$. Summing over admissible renewals gives $\sum_{i=0}^D2^{\max(0,D-1-i)}=2^D$. Multiplying by $2^{-h}$ and summing heights proves R3.4. At $\ell=27$ the eight contributions are $20480,138240,241920,292320,548100,339822,283185/2,100126+1/8$, summing to $14580805/8$. Increasing $\ell$ increases $H_0$ by at least two; the height factor falls at least fourfold while the word-count ratio is at most $34/27$ for the possible $Q\le7$. Thus $U_\ell$ is nonincreasing.

The stronger terminal-height sum has the exact values
~~~math
\begin{array}{c|rrrrrrrrrr}
\ell&25&26&27&28&29&30&31&32&33&34\\\hline
T_\ell&1105820001/32&191899329/32&3952293/4&602147/4&328891/16&38691/16&234&35/2&115/128&3/128
\end{array}
\tag{FR03-R3.6}
~~~
and $T_\ell=0$ for $35\le\ell\le44$, where the cone already implies $E\ge84$. The finite exact evaluations show $T_\ell\le T_{26}$ on $26\le\ell\le44$. Decompose the original weight into root, missed and captured parts; its strict lower $F$ and root weight below one prove R3.3–5. $\square$

**Compute Support.** PINE03/19's committed independent `capacity_audit.py` and `results.txt` reproduce the complete terminal-height sum by two formulas and the CAP27 closed expression; exact evidence pins are in the proposal. TCH26 and EX26 are one formula with two derivations, not two independent constraints.

**Discussion.** The uniform missed bound is non-strict: when $T_\ell=0$ it means the missed set is empty, not $0<0$. For a positive upper the historical strict version remains valid. CAP27's Q7 placeholder is replaced by $100126+1/8$. No strong-code captured mass is inferred here at $\ell\le25$: the displayed $\ell=25$ bound is nonfiring. R1's adaptive representation and R4's literal incoming interface cover those lengths. Generic captured mass does not erase a distinct high-Q labelled subpopulation.

## FR03-R4 — literal incoming words give an all-root integer source

**Status: Proved conditional in independently reviewed BF54/TIF54; assembled export pending review.**

Let $f=(e_{s-54},\ldots,e_{s-1})$ be the **literal** actual incoming 54-edge exponent word, using the cyclic lift when necessary. Put $E^-=\sum f_i$ and use $C_{54}(f)$ from R1.1.

**Bound Result.** With $U_*=2^{85}+2^{45}$ and $b(f)=[2^{-E^-}C_{54}(f)]_{3^{54}}$, every actual selected source, for all live lengths and licensed roots/heads, satisfies
~~~math
\boxed{X_s=b(f),\qquad 0<X_s<U_*<3^{54}.}
\tag{FR03-R4.1}
~~~
For its complete outgoing word $g$ with total exponent $E$ and length $R$, put $c(g)=[3^{-R}(3\cdot2^E-C_R(g))]_{2^{E+2}}$. Then
~~~math
b(f)\equiv c(g)\pmod{2^{E+2}},\qquad
\ell+Q\ge35\Longrightarrow b(f)=c(g)=X_s.
\tag{FR03-R4.2}
~~~
The one actual selected population has at least **8,581,986 distinct literal incoming 54-edge words**.

**Proof.** Incoming composition gives $2^{E^-}X_s=3^{54}X_{s-54}+C_{54}(f)$, hence the ternary residue. The all-root low-height upper is $X_s<\Lambda2^{85}<U_*$. Also $3^{54}=(3^{12})^4 3^6>(2^{19})^4((4/3)2^9)=(4/3)2^{85}>U_*$. Thus the least residue is the absolute source. R1.2 gives the outgoing congruence. The cone implies $3E\ge8(\ell+Q)-29$; when $\ell+Q\ge35$, $E\ge84$ and $2^{E+2}\ge2^{86}>U_*$, proving equality of the least residues. Equal actual incoming words give equal sources; least period prevents distinct selected indices at that integer. Every source weighs less than one and total selected mass exceeds $F$, so at least $\lfloor F\rfloor+1=8,581,986$ words are required. $\square$

**Local converse.** For positive odd $X$ satisfying the incoming congruence, reduction modulo three forces $(2^{f_{53}}X-1)/3$ to be a positive odd integer: its numerator is positive, odd and divisible by three. Divide the residual congruence by three and iterate to obtain the prescribed positive odd predecessors with exact valuations. The outgoing congruence gives the exact finite forward word and next-reset marker by R1. The two chains meet at the same integer. Oldest-predecessor nondivisibility by three, the floor, canonical heights, exact indexed phases, licensed head, genuine ARR membership and shared cyclic paths remain additional predicates.

**Discussion.** A source singleton is not a small incoming-word repertoire. Different formal words can yield the same candidate integer. The 54 mechanical observations do not prescribe 54 exponent letters. At a fixed phase and height, the literal letters must satisfy every reconstructed inequality $L_{s-j}=h+\sum_{i=s-j}^{s-1}(e_i-1)-(U_s-U_{s-j})\ge0$. Uniqueness is not occupancy.

Sources: WILLOW03/23 BF54; BIRCH03/37 TIF54; independent MAPLE03/14, BIRCH03/32 and ASH03/25. BIRCH03/37's root-end weight correction is retained in C8.

## FR03-R5 — one genuine root head pins every late packet root

**Status: Proved conditional in independently reviewed HP35-r2; assembled export pending review.**

**Bound Result.** A nonroot tuple $(s,h,X_s)$ gives root interval $I=(a_s,\Lambda a_s)$, $a_s=X_s/(\Lambda A_s)$. If it meets $x<2^{75}$ then $|I|=\delta a_s<2^{35}$. A fixed actual head $\eta$ of $k$ letters, total exponent $E_\eta$ and numerator $C_\eta$, has odd-terminal class
~~~math
x\equiv c_\eta=3^{-k}(2^{E_\eta}-C_\eta)\pmod{M_\eta},\qquad M_\eta=2^{E_\eta+1}.
\tag{FR03-R5.1}
~~~
If $E_\eta\ge34$, at most one integer root satisfies both. Its sole possible value is
~~~math
c_\eta+M_\eta\left(\left\lfloor\frac{a_s-c_\eta}{M_\eta}\right\rfloor+1\right),
\tag{FR03-R5.2}
~~~
provided it is below $\Lambda a_s$ and passes every genuine root/head filter. If the head endpoint is actually $3\pmod4$, replace the numerator by $3\cdot2^{E_\eta}-C_\eta$ and modulus by $2^{E_\eta+2}$; then $E_\eta\ge33$ suffices.

Every genuine cycle has one first head crossing total exponent 34, ending at $1\le k\le34$. On its original selected population,
~~~math
\boxed{W(\{s\in\mathcal A_\ell:s>k\})>F-35.}
\tag{FR03-R5.3}
~~~

**Proof.** The root interval is the rearranged exact source corridor. Its lower endpoint is below any compatible $x<2^{75}$, proving the width bound. Odd-terminal composition gives R5.1. A lattice of spacing at least $2^{35}$ meets a shorter interval at most once; R5.2 is its least member strictly above the lower endpoint. A genuine head reaches exponent 34 within 34 positive letters. Delete at most 35 indices $0,\ldots,k$, each weighing less than one, from the same selected mass. $\square$

**Discussion.** No arbitrary head or tuple is asserted viable. For the same compatible root the actual head endpoint integer is fixed. Any two exact continuations from it agree on overlapping chronological prefixes by determinism. This is consistency **if the paths exist**, not their attainment. Head-before-source does not imply head-before-the-source's entire 54-edge past.

## FR03-R6 — all-length clock-interior mass and the exact ancestor splice

**Status: Proved conditional in independently reviewed CLK54/HAS54; assembled export pending review.**

Use the true head $k$ from R5 and define
~~~math
\mathcal G_\ell=\{s\in\mathcal A_\ell:s>k+54,\ P_s>30\}.
\tag{FR03-R6.1}
~~~

**Bound Result.** For every live selected length,
~~~math
W(\mathcal G_\ell)>F-180,\qquad P_{s-54}>12>P_k\quad(s\in\mathcal G_\ell).
\tag{FR03-R6.2}
~~~
All 54 ancestors lie after the same true head. For a local candidate the same phase/floor consequence holds when its 54 positive odd predecessor edges are already realized with nonnegative canonical heights, no root crossing, and $30<P_s<\delta x$.

**Proof.** For $0\le T<\delta x$, monotonicity makes $\{t:P_t\le T\}$ one initial prefix through $N$, whose weight is at most $3(T+1/3)/\Lambda=(3T+1)/\Lambda$. At $T=30$ this is below 91. The early set $s\le k+54$ contains at most 89 indices and weighs less than 89. Their union costs less than 180 regardless of overlap. Each of the 54 incoming price terms is below $1/3$, so $P_s-P_{s-54}<18$. Also $P_k\le k/3\le34/3<12$. This proves R6.2. On the stated local domain, the same bound places each predecessor clock in $(0,\delta x)$; $A_j>1$ and $x>2^{71}$ then give the floor. $\square$

For actual incoming word $f$, let $t=s-54$, $V=X_t=(2^{E^-}X_s-C_{54}(f))/3^{54}$, $d=t-k$ and $E_{gap}=m_s-h-E^--E_\eta$. The remaining head-to-ancestor integer attachment is exactly
~~~math
E_{gap}\ge d,\qquad
2^{E_{gap}}V-3^dX_k=\sum_{j=0}^{d-1}3^{d-1-j}2^{p_j},\qquad
p_0=0,\ p_d=E_{gap},\ p_{j+1}-p_j\ge1,
\tag{FR03-R6.3}
~~~
with all induced intermediate canonical heights nonnegative. For an **independently proposed** tuple, sufficiency of the displayed *attained-word* criterion also requires positive odd **both** fixed endpoint integers $X_k,V$, the same licensed head/root and indexed phases, a specified positive exponent word attaining the numerator, and the full legal intermediate height constraints; a formal scalar clock or an un-attained numerator target is not an integer gap.

**Proof of the splice criterion.** An actual path gives R6.3 by composition. Conversely split its numerator at each $p_j$. Reduction modulo $2^{p_j}$ makes the prefix state integral; after division, the remaining suffix numerator is odd and the remaining exponent positive, forcing that state odd. Positive affine prefix numerators give positive states. Consecutive prefix identities enforce the exact valuations and final $V$. Thus a legal word attaining R6.3 supplies the integer gap. Its price is the numerator divided by $3^dA_k$, so exact clock attainment and integer attachment are one condition, not two charges. Endpoint clock order and positive increments imply the intermediate fine-phase tubes. $\square$

**Discussion.** This criterion does not assert attainment by any independently proposed candidate. Positive scalar head-to-ancestor clock order is already automatic on $\mathcal G_\ell$ and cannot supply a new independent rejection. A high-Q subset uses the same union deletion, not a second root or another independently charged early set.

## FR03-R7 — reviewed live 33/57-node reset carriers

**Status: Proved conditional using reviewed SX1–SX3/S4–S6/ND sources; assembled export pending review.**

**Imported proved matching premises.** The independently reviewed ELM SX1–SX3 force eleven pairwise endpoint-disjoint original-selected inversions $(s_i,t_i)$, $s_i<t_i$, $q_{t_i}<q_{s_i}$, on $33\le\ell\le44$, with both endpoints in $Q\ge4$ and one common height and source-oriented 55-cell. PINE S4–S6 force nineteen on $42\le\ell\le44$, with both endpoints in $Q\ge5$. The **earlier** sources share $(h,\chi_{55},r,\ell,Q,C)$, where $R=r+\ell$ and $C=U_{s_i+R}-U_{s_i}$. Their actual first images $v_i=s_i+R$ satisfy $v_i<u$. Later partners need not share the earlier renewal, excess, or full word. These matching premises retain MAPLE03/09's exact independent review; they are not inferred from a new ordinary-count pigeonhole.

**Bound Result.** Pair endpoints and first images form 33 distinct actual states on $33\le\ell\le44$, and 57 on $42\le\ell\le44$, with
~~~math
s_i<v_i<t_i,\qquad X_{v_i}+1=F_{R,\ell+Q}(X_{s_i}+1).
\tag{FR03-R7.1}
~~~
All images are generated by the same map on distinct actual inputs on one orbit.

**Proof.** The source-cell cuts are $\{[-z]_u,0,[z]_u,\ldots,[54z]_u\}$. The reviewed short-return lemma allows same-cell shifts in $1,\ldots,110$ only at $41,53,94,106$. With $\ell\ge33,Q\ge4$, the cone forces $R\ge52$, while PC75 gives $R\le91$. Thus a same-cell image can occur only at $R=53$, whose compatible mechanical count is 31. Equal image/source height would require $G=31$, but $G=\ell+Q\ge37$. No earlier image therefore lies in the common height/cell of any matched source. Common $R$ and nonwrapping give distinct $v_i$. Least period converts distinct phases to distinct integers. Since $t_i$ is a later actual reset, the first next reset after $s_i$ is no later than $t_i$; equality has just been excluded. $\square$

**Discussion.** Original ND1 treated the exceptional $(R,G)=(94,55)$ face, requiring $47\le\ell\le51$, and independently bounded its selected collision subset by weight below 26. On the live range that subset is empty, so no counter or 26-unit deletion is needed here. Preserve its broader conditional source result, not another live budget. Nineteen pairs do not cover $\ell\le41$, and eleven do not cover $\ell\le32$. Long inversion intervals may overlap; disjoint endpoints do not license summing their interval costs independently.

Sources: MAPLE03/08–09, ELM03/04–06, PINE03/07 and /13, OAK03/16 and FIR03/11. These nodes are not a contradiction to the long cycle period.

## FR03-R8 — a root-inclusive chronological capacity reduction

**Status: Proved conditional in reviewed root-corrected TCC1/TCC3; assembled export pending review.**

Fix a licensed integer root $x$ and selected length. Let $\mathcal C_\ell(x)$ be a **finite, proved target-covering** outer list of locally actual complete next-reset packets. A tuple records $(s_c,h_c,X_c,\text{full word},v_c,Y_c,L_{v_c})$, $0\le s_c<u$, $v_c\le u$, and its root eligibility; original selection may be relaxed only outward. A root source imposes $X_c=x,L_0=0,e_0=1$. A root-ending packet imposes $Y_c=x,L_u=0$. Nonroot indices retain their exact root intervals. Put $T_c^{in}=X_c/A_{s_c}$, $T_c^{out}=Y_c/A_{v_c}$, $\omega_c=w_{s_c}$.

An edge $c\to d$ requires $v_c\le s_d$. At equality require $Y_c=X_d$ and equal boundary height. For a proper gap of length $g=s_d-v_c$, require
~~~math
g\ge2,\quad G=U_{s_d}-U_{v_c}+L_{v_c}-h_d\ge1,\quad
T_d^{in}-T_c^{out}\ge\frac{1-(2/3)^g}{A_{v_c}}.
\tag{FR03-R8.1}
~~~

**Bound Result.** The maximum path weight in this directed acyclic graph satisfies
~~~math
W(\mathcal A_\ell)\le M_{chain}(x,\ell)\le M_{chron}(x,\ell)\le M_{root}(x,\ell).
\tag{FR03-R8.2}
~~~
The last maxima drop, successively, the gap-price test and chronological compatibility, but retain one $x$ and at most one source per phase. This covers all $1\le\ell\le44$ **under the target-cover premise**; no numerical upper on the maxima is supplied.

**Proof.** The root is a reset, so genuine selected complete blocks form a chronological subsequence of disjoint next-reset blocks ending by $u$. Their tuples all use the same $x$. Touching boundaries agree. A proper gap joins two resets, so $g\ge2,G\ge1$. Since $e\ge1$, $A_{a+j}\le(3/2)^jA_a$; summing the one clock gives a lower price $(1-(2/3)^g)/A_a$. The formal word with $g-1$ exponent-one letters and final exponent $1+G$ attains that price with legal endpoint heights. This is **formal** sharpness, not integer endpoint attainment. The actual selected tuple sequence is a graph path of its original weight, proving R8.2; dropping constraints enlarges the maximum. $\square$

**Discussion.** A nonroot-only graph bounds all selected mass only after adding $1/\Lambda$ for a possible root source. The root-inclusive version prevents that omission. A full-word outer list exists abstractly from bounded sources, phases and selected budgets; efficient generation and a strict capacity remain unproved. Graph edges are necessary and need not be actual integer gaps. A common-head-labelled late graph requires its own demonstrated target coverage, not merely root pinning.

## FR03-R9 — local incoming ancestry is a scoped method limit, not global gluing

**Status: Proved conditional in BP54/AG1, independently reviewed by ELM03/20 and ASPEN03/19; assembled export pending review.**

Fix an odd **numeric scalar** $x$ in the C2 *numerical* root interval $2^{71}+3\le x<2^{75}$ (so $\delta x>B_*$ on this row), **without asserting a global cycle**. Fix a source phase $666\le s<u$, a legal source height $0\le h\le9$, a positive odd integer $X_s\ge2^{71}$ prime to three, and $1/A_s<P_s<\delta x$, with the corresponding indexed local $A_s,L_s$ and mechanical data. This is a local method-class premise distinct from claiming the whole-cycle C2 floor for arbitrary constructed trajectories. Retain a supplied actual outgoing word with its legal phases and floor. Reversing from $Y$, try $e\in\{2,4,6\}$ when $Y\equiv1\pmod3$, or $e\in\{3,5,7\}$ otherwise; keep the two choices whose predecessor $(2^eY-1)/3$ is prime to three.

**Bound Result.** This generator gives exactly $2^{54}$ distinct incoming 54-edge integer histories at the unchanged source. Each has exact positive exponents, the floor, its indexed fine phases, $0\le L_j\le U_j$, and at least 22 actual height-change edges. On every hypothetical original selected population, a subpopulation of weight above $F-806$ meets this domain, retaining its original outgoing words. This is **per source**, not a simultaneous $2^{54|\mathcal A|}$ assignment.

**Proof.** The three values $2^eY\pmod9$ are $1,4,7$. Exactly two produce positive odd predecessors prime to three and greater than $Y$, and their forward valuations are exactly $e$. Reverse height satisfies $L_j=L_{j+1}+e_j-1-a_j\ge L_{j+1}$. Since $U_s\ge333$ and $e_j-1\le6$,
~~~math
U_{s-i}-L_{s-i}=U_s-h-\sum_{j=s-i}^{s-1}(e_j-1)\ge333-9-6i\ge0\quad(0\le i\le54).
\tag{FR03-R9.1}
~~~
The clock loss is at most $(1-(3/4)^{54})/A_s<1/A_s$. All new clocks therefore remain in $(0,\delta x)$; backwards growth preserves the floor. Every 54 mechanical letters contain at least 22 zeros, each giving a strict forward height down-change when $e\ge2$. Distinct exponent histories have distinct oldest states by determinism.

For the genuine selected population remove $s<666$ (weight below 666), $s+R_s\ge u$ (at most 91 indices, weight below 91), and lower-clearance failures. The latter imply $\theta_s=P_s/x\le(1+\theta_s)/X_s\le\Lambda/2^{71}$ and lie in one initial clock prefix. Its weight is at most $3x/2^{71}+w_T<49$. C2 ensures this threshold is before the terminal clock. One union estimate gives the loss below 806. $\square$

**Anchored corollary.** Prescribing an earlier integer and height at distance $1\le d\le54$ leaves zero histories unless its unique actual $d$-step suffix is an allowed generator suffix ending at $X_s$; otherwise exactly $2^{54-d}$ remain. Several anchors are governed by the earliest; later ones must agree. An earlier reset's exponent-one edge rejects the all-positive-gap family, but mixed histories may still realize the connection. This is not an exclusion of the original multi-change condition.

**Discussion.** The local existential ancestry test supplies no additional source rejection on its stated domain. Actual simultaneous ARR membership, the licensed head-to-source path, interpacket integer gaps and cyclic closure remain omitted gates. Independent pasts and convexified scalar prices do not settle them. The illustrative MAPLE03/12-file sample is not a theorem premise; its known noncanonical root and prefix-clock failure remain negative evidence.

## Residual theorem boundary

For every licensed root/head and possible original selected length $1\le\ell\le44$, the actual sources must simultaneously occupy their correct phases, literal incoming words, complete outgoing words, true reset images and shared chronological integer paths. R1 and R4 represent sources on **all** these lengths. R3 guarantees strong-code mass on $26\le\ell\le44$. The separate, independently checked $\ell=29,Q\ge6$ hybrid lower mass remains supporting under BIRCH03/34 and ASH03/27, pending theorem-level finite-placement approval; it is not a second compulsory weight. R5 and R6 attach one true head and controlled clock fringes. R7 supplies additional actual nodes on its two stated domains. R8 is a necessary capacity reduction and R9 a local method limit. None proves a strict upper on jointly occupied physical paths.

A future uniform bound $M_{chain}(x,\ell)<F$ for a proved covering graph would close its length case. A captured/head-interior subset instead uses its own proved lower threshold. Unions of removed indices must be charged once: root is already among the early head/clock deletions, not an additional loss. These are open implications, not added premises or successful cycle exclusions.

No formal GLB44 allocation, local JH/S41 packet, rational orbit, convexified gap, isolated cylinder or candidate graph is asserted to realize a licensed-root original ARR cycle. Supporting constructions and unresolved proof, evidence and assembly debts are disposed of in the one accompanying F-I inventory. Frozen parent identities and source proofs remain unchanged.

## Source map and exact proposed-text review boundary

The [full F-I inventory](../../2026-10-09-fr03-MAPLE03-16-prop.md) specifies all source claims, blob IDs, committed certificate sources and excluded or held families. The [F-I final peer-uptake proposal](../../2026-10-09-fr03-MAPLE03-19-prop.md) maps the exact r1 independent reviews ELM03/26, PINE03/22 and ASH03/31 to unchanged core formulas and this r3 clarification delta. The source-reviewed SPRUCE03/42 F-C handoff is now published. Source-level and r1-text acceptance do **not** independently clear this r3 assembled text or PINE's own repaired R2/R3 export clauses.

| Proposed FR03 code | Primary source and independent source review | Exact-text review still required |
|---|---|---|
| R1 | SPRUCE03 PC75/RUL2/APR1; ELM03/13, OAK03/14, ASH03/16, MAPLE03/14 | PINE03 and ELM03 on adaptive short-word/source quantifiers |
| R2 | SPRUCE03 PC75; ELM03/13 arithmetic and semantic audit; PINE03/20 reviewed earlier F-C text | PINE03 on this exact r2 unsplit \(V_\ell\), all-source scope and strict-zero treatment |
| R3 | SPRUCE03 CAP27 and EX26, WILLOW03 TCH26; WILLOW03/29 and PINE03/19 | PINE03 on terminal-height \(T_\ell\), zero boundary and combined captured mass |
| R4 | WILLOW03 BF54, BIRCH03 TIF54; MAPLE03/14, ASH03/25 and BIRCH03/32 | ASH03 on actual-\(X_s\) F-T wording; uninvolved ELM03/PINE03 on height-vector discussion |
| R5 | MAPLE03 HP35-r2; ASH03/19, BIRCH03/30, SPRUCE03/39 | ELM03 on one actual head/root/packet and singleton handling |
| R6 | BIRCH03 CLK54/HAS54 and MAPLE03 JG1 supporting algebra; ASH03/25/28 | ELM03/PINE03 on broadened actual head-to-ancestor gap quantifiers |
| R7 | ELM03 SX1–SX3, PINE03 S4–S6, MAPLE03 ND2/ND3; MAPLE03/09, PINE03/13, OAK03/16 | ASH03/ELM03 on exact matching imports and live domain |
| R8 | OAK03 root-corrected TCC1/TCC3; SPRUCE03/40 and ELM03/22 earlier-proposal review | ELM03 on final common-head/root graph and unproved strict capacity |
| R9 | MAPLE03 BP54/AG1; ELM03/20 and ASPEN03/19 source reviews | ELM03/ASH03 on local-method and one-weight scope |

**Supporting evidence deliberately not promoted here:** the former draft R10 hybrid \(\ell=29,Q\ge6\) finite sum remains reviewed at source scope in BIRCH03/34 and ASH03/26–27, with exact derivation and fraction preserved in [F-I draft 1](../../2026-10-09-fr03-MAPLE03-16-files/results/FR03-results.md) and the BIRCH03/43 correction. It is a distinct selected-subpopulation lower bound, but it neither discharges a finite obstruction closing a covered selected length nor has a reviewed landmark/closure-critical promotion judgment. Future promotion needs an explicit results-standard placement decision, evidence and independent revised-text review.

**Held outside the reduced core:** FIR SC41-r3; conditional HCC1/FG-P3; expanded 63/75/87-node cohorts; PINE C42/C46/T94 finite subtypes; physical WILLOW SC3/SC4; optional BIRCH future-floor screens; formal F-M GLB44/GLBS452. Their work and evidence remain preserved and separately scoped in the /16 inventory. Formal, rational, convexified or scalar-root local controls are not original ARR integer-cycle realizations.

**Reviewed-r1/delta boundary:** ELM03/26 independently accepts the r1 C1–C8, R4 height identity and R5–R9 with scope repairs; PINE03/22 accepts the R1–R3 mathematics while requiring uninvolved review of PINE20-origin R2/R3 export repairs; ASH03/31 accepts r1 R4.1–2, R6.1–2 and the finite R10 mathematics but defers its placement. PINE22 and BIRCH45 independently endorse omission of R10 as primary FR authority. SPRUCE42 delivers the formerly missing F-C primary handoff. Their reviewed target was r1 blob `c7ce212a443fe0b04a178c4badc13957b4b817eb`, **not** this r3 file. Only the three displayed interpretation repairs, R10 deletion and new editorial source-map/provenance sections differ from the originally reviewed core; a new exact-text delta receipt remains necessary.

**Unproved closing implication:** for one actual head/root and every live selected length \(1\le\ell\le44\), a target-covering common-source integer/phase/complete-word/actual-reset/shared-integer-path relation must have occupied canonical weight strictly below the original compulsory lower bound. No result here proves that strict upper.
