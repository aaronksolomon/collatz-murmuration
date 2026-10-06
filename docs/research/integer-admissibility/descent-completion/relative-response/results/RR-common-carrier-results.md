# Common-carrier strictness and finite-seam limits

Date: 2026-09-24. Status: Proved analytic results RR-R40–RR-R42, accepted by the independent REX1 source review and integrated under maintainer authorization; post-integration verification remains separate.

This file follows the [results standard](../../../../results-file-standard.md). Provenance: [CFOX1 common witness](../../../coordination/rounds/cr02/2026-09-23-cr02-CFOX1-01-work.md), [CFOX1 paired/fixed-window proof](../../../coordination/rounds/cr02/2026-09-23-cr02-CFOX1-01-files/results/seam-window-boundary.md), [TIGR1 strictness proof](../../../coordination/rounds/cr02/2026-09-23-cr02-TIGR1-01-files/results/inverse-height.md), [REX1 review](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-rev.md) and [integration receipt](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-03-int.md). Paired strictness is integrated once with both authors credited.

## Common Result Context

Import the complete [frozen common-carrier model](RR-common-carrier-model.md), including all record fields, scalar gates, source constraints, exact integer relation and deliberate omissions. The symbol $\mathscr R_{\mathrm{base}}^{R0}$ always denotes that unchanged model, not a stronger source-height refinement. Its common domain is

```math
n=u+z,\quad 0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad\omega_t=2^{m_t}3^{u-1-t}.
\tag{RR-CC.1}
```

For a legal source, $x_L=D^{-1}\sum_t\omega_t2^{-L_t}$ and $m_{\mathrm{mech}}=D^{-1}\sum_t\omega_t$. Sources, anchored states and observed trajectories must all belong to one common witness. In particular the mandatory $g=1$ anchors force

```math
x_0=x,\qquad x_1=(3x+1)/2,\qquad x_{u-1}=(4x-1)/3.
\tag{RR-CC.2}
```

Import the source-aware predecessor/successor constraints and terminal floors of [DX-R24–R25](../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md). They are sound extra cuts, not automatically imposed by R0. Exact legal height-one hull membership is already imposed by R0.

## RR-R40 — Full sparse common witnesses with exact repayment saturation

**Bound Result. Status: Proved for the declared partial comparator.** Suppose

```math
u\ge9,\qquad\log_2 3<n/u<8/5,\qquad 0<4096D\le3^u.
\tag{RR-R40.1}
```

There is a nonreconstructing record with $g=1$, $H=1$, $(\ell,K,M)=(2,3,2)$, an integer $x\in J_\theta$ and one common source satisfying

```math
\begin{gathered}
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,\\
\operatorname{Demand}_\theta(x)=\operatorname{Budget}_\theta(x)
=\log\frac{3x+1}{3x}+\log\frac{4x}{4x-1}.
\end{gathered}
\tag{RR-R40.2}
```

There are infinitely many positive coprime rows satisfying (RR-R40.1).

**Proof. Legal sources and record.** Put $E=\{t:a_t=0\}$, $S=E\setminus\{0,7\}$ and $k=u-z-1$. The slope strip gives $a_4=0$, $a_5=a_6=1$, $a_7=0$, $a_8=1$, $m_6=9$, $m_7=11$; also $a_0=0$, $a_1=a_{u-1}=1$. There are no consecutive zeros in $a$, since $z/u>1/2$. The indicator profiles of $S\cup\{6\}$ and $S\cup\{7\}$, denoted $L^{(6)},L^{(7)}$, are isolated legal height-one supports avoiding $0,1,u-1$. Each has histogram $c_1=k,c_0=z+1$ and rise $R=k$. Both give the record

```math
A=\{0,1,u-1\},\quad h|_A=0,\quad
O=\{0,u-1\},\quad W_0=11,\quad W_{u-1}=10,
\quad (g,\ell,K,M)=(1,2,3,2).
\tag{RR-R40.3}
```

The 11 factor induces anchor1 and only the further cap $L_2\le1$; terminal10 gives $L_0\le0$. Both sources comply. Their distinct words have the same record.

**Root and source mixture.** Write $r_i=x_{L^{(i)}}$. Then

```math
r_6-r_7=\frac{\omega_7-\omega_6}{2D}
=\frac{256\,3^u}{6561D}>72.
\tag{RR-R40.4}
```

Choose

```math
x=31+72\left(\left\lfloor\frac{r_7-31}{72}\right\rfloor+1\right),
\quad \tau=\frac{x-r_7}{r_6-r_7},\quad
 y=(1-\tau)2^{-L^{(7)}}+\tau2^{-L^{(6)}}.
\tag{RR-R40.5}
```

Then $0<\tau<1$ and $\operatorname{Green}(y)_0=x$. This is a convex combination of genuinely legal sources with the same record, hence lies even in the exact legal height-one hull and obeys every capped signed support and adjacent inequality. It is not itself represented as a dyadic legal source. Its only fractional coordinates are $y_6=1-\tau/2$ and $y_7=(1+\tau)/2$. Both endpoint roots are in the attained $g=1$ PS hull; their convex interpolation is also in that hull. Since $x\equiv31\pmod{72}$ implies $x\equiv7\pmod{12}$, all root pins hold.

**Scalar gates.** Here $\sigma=R=k$, $H=1$ and $1\le k\le z-1$. For $t\in E$, the fractional part of $tn/u$ is less than $1-z/u$, so $\omega_t/3^u>(1/3)2^{z/u-1}>1/4$. At site6, $\omega_6/3^u=512/2187>2/9$; site7 also exceeds $2/9$. Each supported site lowers the numerator by more than $3^u/9$. Therefore both endpoint sources and their mixture satisfy

```math
m_{\mathrm{mech}}-x>\frac{k\,3^u}{9D}
=\max\left\{\frac{\sigma}{12(\Lambda_{n,u}-1)},
\frac{R}{9(\Lambda_{n,u}-1)}\right\}.
\tag{RR-R40.6}
```

Also $R/c_0=(u-z-1)/(z+1)\ge1/3$: this is $3u-4z\ge4$, which follows from $z<3u/5$, $u\ge9$ and integrality. Thus the edit-entropy gate is saturated. Each mechanical weight is greater than $3^u/6$, giving $m_{\mathrm{mech}}>u3^u/(6D)$ and $2^{\ell_0}\ge2m_{\mathrm{mech}}>u\ge c_0$. Hence $c_0\le(2\ell_0+1)3^{\ell_0}$ whenever that gate applies. Selected distinct-prefix populations have at most two members and $R\ge1$, so their saturated bounds $N\le(2d+1)3^d$ hold for $d=1,2$. All recorded scalar gates pass.

**Integer anchors and segments.** The same source gives (RR-CC.2). The class $31\pmod{72}$ gives $x\equiv7\pmod8$ and $x\equiv4\pmod9$. The three anchored states are positive odd units, ordered $x<(4x-1)/3<(3x+1)/2$. Their actual OddNext images are $(3x+1)/2$, $(9x+5)/4$, $x$, which are pairwise distinct. The observed two-step endpoints are $(9x+5)/4$ and $x$, again distinct. This checks the whole anchored inventory, including the unobserved anchor1. Every R0 clause now has the same source/state witness; applicable DX matching and repair consequences follow from this feasible tuple rather than an independent assignment.

**Saturation.** For any $y'\in\mathscr Y_\theta(x)$, the mandatory anchor sources and Green recurrence fix all three states in (RR-CC.2). The continuous observed objective is constant and its exact ceilings are those integers. The constructed integer tuple attains every ceiling simultaneously in $\mathscr I_\theta(x)$. Since $f(s)=\log(1+1/(3s))$ is decreasing, the integer minimum equals the continuous constant. This proves (RR-R40.2).

Upper continued-fraction approximants $n/u$ to the irrational $\log_2 3$ have $n-u\log_2 3\to0^+$ and hence $D/3^u\to0$. Infinitely many eventually meet all gates.

**Discussion.** This strengthens the model-specific boundary beyond bare GC-R8 saturation or RR-R39's weak hull circuits: legal-source hull, root arithmetic, integer anchors and actual segments survive simultaneously. No valid demand lower bound and budget upper bound for this unchanged objective can yield Demand $>$ Budget on this family. This is not survival of omitted basin/global tests, a cycle, or a limit on other observation policies.

A two-bit observation at phase5 distinguishes the two movable sites: 11 fixes $y_6=1/2$, while10 fixes $y_6=1$. Either eliminates the displayed strict mixture. It does not establish emptiness of all sources at the same root or mandatory zero entry into a rejected record.

## RR-R41 — Parameterized strictness of discrete predecessor constraints

### Height-two family

**Bound Result. Status: Proved.** Suppose

```math
u\ge192,\qquad19/12<n/u<8/5,\qquad 15000D\le3^u.
\tag{RR-R41.1}
```

There is a nonreconstructing $H=2$ record with $(g,\ell,K,M)=(1,1,3,1)$ and integer $x\in J_\theta$ such that

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,
\qquad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\cap\Phi_{\mathrm{PRE}}=\varnothing.
\tag{RR-R41.2}
```

Here $\Phi_{\mathrm{PRE}}$ is DX-R24's predecessor support cut at phase $u-2$ before the terminal anchor. The same record contains exponentially many legal profiles.

**Proof.** Let $E$ consist of even $t$ with $10\le t\le u-3$ and $a_{t-1}=1$. Write $N=|E|$, $q=1+\lfloor N/2\rfloor$, and choose a fixed set $S\subset E$ of size $q-1$. Counting the unit increments on odd positions and discarding at most six boundary positions gives $N\ge z-\lceil u/2\rceil-6>u/12-7$, so $N\ge2$. Put base heights zero at $0,1,u-1$ and one elsewhere; add height-two peaks at $S\cup\{4\}$ or $S\cup\{6\}$. The slope strip gives $a_1=a_3=a_5=1$. All peaks are isolated and entered on legal unit increments. Both profiles are legal with

```math
(c_0,c_1,c_2)=(3,u-3-q,q),\quad R=q+1,
\quad A=\{0,1,u-1\},\ h|_A=0,\ O=\{0\},\ W_0=1.
\tag{RR-R41.3}
```

Any choice of $q$ peaks from $E\cup\{4,6\}$ has this record. Hence

```math
|\mathscr C_\theta|\ge {N+2\choose q}\ge\frac{2^{N+2}}{N+3},
\qquad N>u/12-7.
\tag{RR-R41.4}
```

For the two endpoint roots,

```math
r_6-r_4=\frac{\omega_4-\omega_6}{4D}
=\frac{16\,3^u}{2187D}>108,
\qquad
x=67+108\left(\left\lfloor\frac{r_4-67}{108}\right\rfloor+1\right).
\tag{RR-R41.5}
```

Their strict source interpolation at root $x$ belongs to the same-record legal-source hull, hence satisfies the full capped signed relaxation and observed caps. It lies in the attained PS root hull and $x\equiv7\pmod{12}$. The states (RR-CC.2) are positive odd units and distinct. OddNext sends $x$ to $x_1$ and the terminal state to $x$. The image of $x_1$ is neither $x_1$ (the only positive fixed point is1) nor $x$: the latter would require $(2^{e+1}-9)x=5$ for $e\ge1$, which has no positive integer solution. Thus the anchored injection holds; the single observed one-step segment is actual.

Here $\sigma=u-3$, $H=2\le R\le z-1$, and $R\le u/4+2\le3\sigma/4$. Every interior source value is at most1/2 and every $\omega_t>3^u/6$, so the root loss is strictly greater than $\sigma3^u/(12D)\ge R3^u/(9D)$. The $c_0=3$ entropy gate is saturated and immediate, and the only selected-prefix population is one. This proves all R0 gates.

Finally $x\equiv67\pmod{108}$ makes the terminal state 8 modulo9. DX-R24 permits predecessor heights only $3$ or $5$ modulo6, so no height in $\{0,1,2\}$ is possible. The cut excludes every source at the same record/root, proving (RR-R41.2). The observed objective is the fixed value $f(x)$ and the integer tuple attains its ceilings, so Demand=Budget, not a positive F2 margin.

### Paired height-one family inside the exact legal hull

**Bound Result. Status: Proved.** Strengthen (RR-R40.1) to $8192D\le3^u$. Retain its record and sources. There are integer roots in their interpolation interval giving both

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,
\qquad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\cap\Phi=\varnothing,
\qquad\operatorname{Demand}_\theta(x)=\operatorname{Budget}_\theta(x),
\tag{RR-R41.6}
```

with either the one-edge predecessor cut or a two-edge integer predecessor cut. Moreover,

```math
|\mathscr C_\theta|\ge2^{2z-u-1}.
\tag{RR-R41.7}
```

**Proof.** The interval width in (RR-R40.4) now exceeds216. Choose its first interior root in either class $c=175$ or $c=31$ modulo216:

```math
x=c+216\left(\left\lfloor\frac{r_7-c}{216}\right\rfloor+1\right),
\qquad c\in\{175,31\}.
\tag{RR-R41.8}
```

Both classes retain $x\equiv31\pmod{72}$, so the entire R0 construction and saturation proof apply. For $c=175$, $x\equiv67\pmod{108}$ and the one-edge height requirement is at least3, impossible at $H=1$. For $c=31$, $x\equiv31\pmod{108}$; DX-R25 requires $\max(L_{u-3},L_{u-2})\ge2$. Equivalently, the first predecessor can only have height1 and is1 modulo3; at $a_{u-3}=0$ and $H=1$, its earlier predecessor would have exponent1 and would not be integral. Let $\Phi_{\mathrm{two}}$ require two compatible positive odd unit predecessors with heights permitted by the record and the two exact odd edges. This is zero-necessary and its feasible height-pair set here is empty. Either cut rejects the whole relation, not merely its exhibited mixture.

For (RR-R41.7), the circular increment word has no00 and no111 because $1/2<z/u<3/5<2/3$. Its unit runs have lengths one or two, with exactly $2z-u$ double runs. A height-one peak at a zero position preceded by11 can be shifted back one position. Exclude the cyclic zero at0, whose peak is absent. The remaining $2z-u-1$ toggles preserve the head/tail, histogram, isolated supports and rise. They are independent: a next zero at distance two is not preceded by11 and cannot shift toward the prior peak; otherwise distance at least three remains at least two after shifting. No toggle touches anchors0,1,$u-1$. This proves the exponential same-record count.

**Discussion.** The height-two construction is TIGR1's; the height-one source/saturation construction is CFOX1's. CFOX1's $175\pmod{216}$ pairing and TIGR1's $31\pmod{216}$ pairing are different strictness specializations of that shared construction, not duplicate independent theorems. All parameter gates admit infinitely many upper-approximant rows. No observation budget is enlarged, no exact-profile floor is introduced, and no zero is assumed to exist. These are strictness statements against R0's explicitly partial comparator, not whole-row exclusion or superiority over omitted repository-wide tests.

## RR-R42 — Survival of every fixed finite seam-window policy

**Bound Result. Status: Proved.** Fix integers $b\ge1$, $\ell\ge1$ independently of the row and put

```math
\begin{gathered}
b_+=b+\ell+2,\quad
A=\{0,\ldots,b_+\}\cup\{u-b,\ldots,u-1\},\\
O=\{0,\ldots,b\}\cup\{u-b,\ldots,u-1\},\quad
K=2b+\ell+3,\quad M=2b+1.
\tag{RR-R42.1}
\end{gathered}
```

On all sufficiently far upper continued-fraction approximant rows $n/u$ to $\log_2 3$, there is a nonreconstructing same-policy record with $g=1$, $H=1$, an integer $x\in J_\theta$, and one source satisfying

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,
\qquad \operatorname{Demand}_\theta(x)=\operatorname{Budget}_\theta(x).
\tag{RR-R42.2}
```

The constructed witness also survives DX-R24's predecessor source-support cut at every anchor and its one-generation successor source alignment, including the joint rise/histogram screens. These extra cuts are not asserted to be part of R0.

**Proof. Interior movable pair.** The limiting increment sequence at slope $\log_2 3-1$ has no adjacent zeros, no three adjacent ones and infinitely many11 pairs. The first two facts follow from counts over intervals of length two and three; finitely many11 pairs would force eventual density at most1/2, contrary to the slope. Choose a fixed $t_*>b_++3$ with $a_{t_*-1}=a_{t_*}=1$ in that limiting sequence. For sufficiently close upper approximants this finite pattern stabilizes and $t_*+3<u-b-1$. Its neighbors satisfy $a_{t_*-2}=a_{t_*+1}=0$ and $a_{t_*+2}=1$.

With $E=\{t:a_t=0\}$, let $L^-$ be the indicator of $E\setminus\{0\}$ and obtain $L^+$ by moving the peak at $t_*+1$ to $t_*$. Both are legal isolated height-one supports, with $c_1=R=\sigma=k=u-z-1$ and $c_0=z+1$. They agree on the two seam arcs and are different internally. Read the observed factors and anchors from their common arcs. A length-$\ell$ factor contains at most $\ell$ odd starts, so the prefix allowance in (RR-R42.1) contains every induced anchor and next-odd cap, including windows crossing the seam.

The root interval obeys

```math
r_+-r_-=\frac{\omega_{t_*+1}-\omega_{t_*}}{2D}
=\frac{\omega_{t_*}}{6D}>\frac{3^u}{27D}.
\tag{RR-R42.3}
```

Indeed $\omega_{t_*+1}=4\omega_{t_*}/3$. Eligibility gives $\{t_*z/u\}<z/u$, so $\omega_{t_*}/3^u>(1/3)2^{t_*\bar\varepsilon_{n,u}-z/u}=(2/9)2^{(t_*-1)\bar\varepsilon_{n,u}}>2/9$. Every ordinary supported zero-position weight is greater than $3^u/4$, as in RR-R40. Thus both sources and every strict mixture obey root loss $>k3^u/(9D)$. Eventually $k/(z+1)\ge1/3$, so the zero-height entropy gate passes as before. For selected distinct-prefix subsets, $N\le M$ is fixed and eventually $k/N\ge1/3$; also $N\le2^d\le(2d+1)3^d$. All scalar gates hold.

**Finite actual itinerary.** Use auxiliary common blocks: a prefix $P_*$ through the odd bit at phase $b_++1$, and a suffix $V_*$ starting at phase $u-b-1$. Write their physical lengths $p,a$ and suffix odd count $s=b+1$. These blocks, lengths and grades eventually stabilize: initial positions depend on finitely many floors of $jn/u$, and terminal positions on $m_{u-j}=n-\lceil jn/u\rceil$. Irrationality makes each finite floor/ceiling pattern stable. The moved pair is outside both blocks.

Choose a root class satisfying

```math
x\equiv\operatorname{ent}(P_*)\pmod{2^p},\qquad
2^a x-\rho(V_*)\equiv0\pmod{3^s}.
\tag{RR-R42.4}
```

Among the three lifts of the second congruence modulo $3^{s+1}$, exactly one makes $B(x)=(2^a x-\rho(V_*))/3^s$ divisible by three; choose either other lift. CRT gives a fixed class $x\equiv\xi\pmod Q$, $Q=2^p3^{s+1}$. The prefix11 and suffix10 retain the original pins. The suffix endpoint equation and parity-cylinder identity give the actual suffix itinerary from integer $B(x)$; the prefix congruence gives the actual forward prefix.

On the concatenation $V_*P_*$, counting the seam only once, every physical state is $A_i x+B_i$ with $A_i>0$. Distinct physical times have distinct slopes, since the intervening nonempty block has multiplier $3^q/2^d\ne1$. Hence the finite threshold

```math
X_*=1+\max\left(0,\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right)
\tag{RR-R42.5}
```

ensures positivity and pairwise distinctness for $x>X_*$. Starting at the unit suffix entrance, actual shortcut evolution preserves being prime to three. The auxiliary blocks contain the predecessor and successor odd phase of every anchor and all observed endpoints.

Along upper approximants, $D/3^u\to0$ and $u\to\infty$. Eventually (RR-R42.3) exceeds $Q$ and $r_->m_{\mathrm{mech}}/2>u3^u/(12D)>X_*$. Choose

```math
x=\xi+Q\left(\left\lfloor\frac{r_--\xi}{Q}\right\rfloor+1\right),
\quad\tau=\frac{x-r_-}{r_+-r_-},\quad
 y=(1-\tau)2^{-L^-}+\tau2^{-L^+}.
\tag{RR-R42.6}
```

This source lies in the same-record exact legal height-one hull and has root $x$. Recursing the common Green equation along its fixed prefix and suffix shows that all anchored states are the prepared integer itinerary states. They and the observed endpoints are positive, unit and distinct; OddNext is injective on the anchored inventory. The PS hull and CRT give $x\in J_\theta$. All of R0 is therefore satisfied simultaneously.

**Saturation and extra cuts.** At fixed $x$, all sources in $\mathscr Y_\theta(x)$ have the same source coordinates on the contiguous anchored arcs. The Green recurrence pins all their anchored states forward/backward from the root. The observed objective and exact ceilings are constant; the actual integer tuple attains them, proving (RR-R42.2) by the decreasing-cost argument of RR-R40.

At every one-generation predecessor/successor position, the two legal sources still agree. Their dyadic values and the prepared actual integer itinerary satisfy the predecessor unit test and the successor source equality. Both legal profiles witness feasibility of the jointly augmented heights, histogram and exact rise, so the shared variation/residual-inventory screens also pass. No independent per-site optimizer is substituted.

**Discussion.** The quantifiers are fixed $b,\ell$, then sufficiently far upper-approximant rows. This is not survival under arbitrary interior or adaptive observations, increasing propagation depth, every analytic certificate, or a universal certificate-size lower bound. The root classes here are chosen to satisfy the extra local arithmetic, unlike the intentionally rejected classes of RR-R41.

At the interior phase $t_*-1$, a two-bit observation distinguishes11 from10 and fixes $y_{t_*}$ to1/2 or1, respectively. Either removes the particular strict mixture. Other sources at the same root can remain. Unlimited phase propagation can eventually reach the fractional sites and become reconstructive.

In particular this theorem does not refute [GC-R11's all-rise cover](../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md): the two legal sources have different exceptional rise locations and cannot both occupy the same complete all-rise record.

## Open boundary and evidence

RR-R40–R42 establish common-witness nonvacuity, nonredundant discrete strictness, and a fixed-seam method limit. They prove no all-root/all-height/all-gap rejection, neutral-child existence, noncoprime transfer, or new full-row exclusion. R0's deliberately omitted global constraints remain omitted.

**Compute Support.** The fixed source/anchor/segment/strictness fixtures are independently checked in the [REX1 audit record](../../../coordination/rounds/cr02/2026-09-24-cr02-REX1-02-files/run.md). The parameterized and finite-seam proofs are analytic; no numerical census or author-reported operation count is a theorem premise.
