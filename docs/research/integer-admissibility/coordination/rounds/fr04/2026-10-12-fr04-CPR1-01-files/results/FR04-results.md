# FR04 — actual selected-source returns and conditional capacity interfaces
2026-10-14 closure supplement: FR04-R9–R14; [adoption and exact review boundaries](../../../cr14/2026-10-14-cr14-CPR1-17-int.md). Earlier result identities and domains remain.


Date:2026-10-12. Status: adopted, independently reviewed conditional analytic results.

This file follows [results-file-standard.md](../../../../../../results-file-standard.md). Its mathematical statements and derivations are the independently accepted MAPLE04/09 assembly, with labels renamed. Hypothetical-cycle context is a premise, not an existence assertion.


The2026-10-12 extension is adopted in [CPR1/13](../../../cr14/2026-10-12-cr14-CPR1-13-int.md), including independent changed-export review and exact source identities.

## Common Result Context

### 2.1. One genuine cycle, one numerical root and one selected length

Fix a hypothetical positive odd integer cycle of **least odd period** $u$, with the adopted canonical root and physical floor. All licensed numerical root intervals, all sixteen S129 **head classes**, and unrestricted positive integer exponents are retained. Sixteen head classes are not sixteen numerical roots. The root is not assumed to be the cycle minimum, and no determinant-primality assumption is added. The fixed row and standing imported inequalities are

```math
\begin{gathered}
(n,u,z)=(217976794617,\ 137528045312,\ 80448749305),\quad n=u+z,\quad \gcd(u,z)=1,\\
D=2^n-3^u>0,\quad \Lambda=\frac{2^n}{3^u}=1+\delta,\quad
0<\delta<2^{-40},\quad u\log_2\Lambda<\frac14,\\
\min_tX_t\ge2^{71},\qquad
2^{71}+3\le x=X_0=X_u<2^{75},\qquad
\delta x>B_*=\frac{21218888209}{10}.
\end{gathered}
\tag{FR04-C1}
```

For $0\le t\le u$, set $U_t=\lfloor tz/u\rfloor$, $q_t=[tz]_u$,
$B_t=t+U_t-L_t$. The actual canonical heights and exponents obey

```math
L_0=L_u=0,\quad L_t\ge0,\quad
e_t=B_{t+1}-B_t\ge1,\quad
2^{e_t}X_{t+1}=3X_t+1,\quad \sum_{t=0}^{u-1}(e_t-1)=z.
\tag{FR04-C2}
```

Define $A_t=3^t2^{-B_t}$, $P_t=X_t/A_t-x$, $w_t=(\Lambda A_t)^{-1}$ and $W(S)=\sum_{s\in S}w_s$. Then

```math
A_t=2^{L_t+q_t/u}\Lambda^{-t/u},\quad
P_0=0,\quad P_u=\delta x,\quad
P_{t+1}-P_t=\frac1{3A_t},\quad
W(\{0,\ldots,u-1\})=\frac{3\delta x}{\Lambda}.
\tag{FR04-C3}
```

At $0<t<u$, $A_t>2^{L_t}$ and $0<w_t<2^{-L_t}\le1$; $A_0=1$ and $w_0<1$. The terminal root is the actual $X_u=x$ and has endpoint clock weight $w_u=1$ when an image formula uses it; it is not an additional selected source.

Import **the original ARR selection in adopted FR03-C7 / parent FR02-R6**, including its actual reset markers and weight assignment; adopted FR03-R2 reduces its selected length to 1–44. It supplies **one actually selected** $\ell\in\{1,\ldots,44\}$ and its original source population $\mathcal A_\ell$ with

```math
W(\mathcal A_\ell)>F=\frac{145893750}{17}.
\tag{FR04-C4}
```

The quantifier is not 44 simultaneously heavy populations. Nor is $\mathcal A_\ell$ redefined as all independently feasible local packets satisfying the following necessary constraints.

Each actual selected source $s$ is a reset valley with $e_s=1$ and $e_{s-1}\ge2$ under the cyclic convention. Write $h_s=L_s\in\{0,\ldots,9\}$, $1\le r_s\le47$ for its maximal run of exponent-one edges, and its complete outgoing reset word as
$\mathbf g_s=(1^{r_s},2+d_{s,1},\ldots,2+d_{s,\ell})$, where $d_{s,i}\ge0$ and $Q_s=\sum_i d_{s,i}$. Thus

```math
R_s=r_s+\ell,\quad G_s=\ell+Q_s,\quad E_s=R_s+G_s=r_s+2\ell+Q_s,\quad
2\ell+5Q_s\le3r_s+29,\quad v_s=s+R_s\le u.
\tag{FR04-C5}
```

Here $v_s$ is the **true first following reset**, and $Y_s=X_{v_s}\equiv3\pmod4$. A source-internal pair means two members of the *same named subset* of this original selection, in their actual chronological order.

### 2.2. Head, literal words, cells and retained captured sets

Let $k$ be the first actual cumulative-exponent crossing of 34; $1\le k\le34$ and $H=X_k$ obeys $H+1<2^{95}$. Every retained interior source uses this same head, not a separately chosen head.

Let $\mathbf f_s=(e_{s-54},\ldots,e_{s-1})$ be the actual literal incoming54 word, using the actual cyclic convention when necessary. For the nonwrapping head-interior sources $s>k+54$, define

```math
C_s^-=\sum_{j=s-54}^{s-1}(e_j-1),\qquad
\Gamma_s=\sum_{j=k}^{s-55}(e_j-1)
=U_s-U_k+L_k-h_s-C_s^- .
\tag{FR04-C6}
```

“Mixed” means $\mathbf f_s$ contains at least one exponent-one edge; “all-positive” means each incoming surplus $e_j-1$ is positive.

The source-oriented 55-cell is the strict interval of $q_s$ determined by
$\{[-z]_u,0,[z]_u,\ldots,[54z]_u\}$. Its phase cut indices are precisely $u-1,0,\ldots,54$. Adopted FR02-R6.6 gives 56 widths: three of $414308493$, fifteen of $2274365983$, and thirty-eight of
$d_{\max}=2688674476< u/50$. Denote the cell by $\chi_s$. A common cell fixes the mechanical factor, not the literal incoming54 word.

Adopted FR03-R4 gives $X_s=b(\mathbf f_s)$ for the actual incoming word: its least positive residue modulo $3^{54}$ is the absolute source because the adopted upper $U_*=2^{85}+2^{45}$ is below $3^{54}$. The complete outgoing cylinder fixes the least positive residue $c(\mathbf g_s)$ modulo $2^{E_s+2}$. Its absolute equality follows whenever $\ell+Q_s\ge35$. It also follows from the **dynamic capture** condition $E_s\ge h_s+75$: by (FR04-C1–3),

```math
0<X_s=A_s(x+P_s)
<\Lambda\,2^{h_s+76}
\le\Lambda\,2^{E_s+1}<2^{E_s+2},
\qquad X_s=c(\mathbf g_s).
\tag{FR04-C7}
```

This second argument is valid on every genuinely captured retained source, including CB10 at $\ell=27,\ldots,31$. It does not give capture or outgoing absolute equality to the full-original length-25 HWX population. Distinct actual source phases have distinct integers by least period; in particular their literal incoming54 words are distinct.

For $26\le\ell\le44$, $\mathcal R_\ell$ denotes exactly SPRUCE-CIS's retained original set: dynamically captured complete words, phase at least 900, $P_s>30$, noncut, and the $(R,G)=(53,31)$ exceptional face removed. Its actual reset block has $R_s\ge47$ and its true image lies outside the source height/cell. Define the different hard predicates

```math
H_7(s):=(h_s\le6)\ \lor\ \operatorname{mixed}(\mathbf f_s),\qquad
H_8(s):=(h_s\le7)\ \lor\ \operatorname{mixed}(\mathbf f_s).
\tag{FR04-C8}
```

The names H7/H8 specify these exact predicates, not interchangeable source budgets.

**Imported proved conditional / Bound Result — retained CXM tiers.** The independently accepted SPRUCE-CXM source intersection also retains the length-26 captured domain:
```math
W\bigl(\mathcal R_\ell\cap
(\{h_s\le H-1\}\cup\{\operatorname{mixed}(\mathbf f_s)\})\bigr)>
F-991-T_\ell-N_\ell-2^{-H}
\left\lfloor\frac{80940545457}{62+\ell}\right\rfloor ,
\quad H\in\{7,8,9\}.
\tag{FR04-C9}
```
Here $T_\ell$ is exactly the adopted FR03-R3.6 missed-capture upper and
$N_\ell=\binom{30}{31-\ell}$ for $26\le\ell\le31$, zero thereafter.
The proof subtracts the union of CIS deletions and ELM-B1's upper on the same high/all-positive original sources, not a separate marginal lower.
In particular H9 gives weight $>5615742899/8704$ on 26..44, H8 gives $>8732286107/2176$ on 27..44, and H7 gives $>501004651/1088$ on 27..44, improving to $>31515795/17$ on 32..44.
These exact source tiers, with WILLOW04/05 and ASH04/07 acceptance, are imported dependencies. At length 26 the H8 estimate does not fire; preserve the H9 carrier separately from the full-original high-$Q$ theorem.

<a id="fr04-r1"></a>

## FR04-R1 — shared selection, clock and pairing lemmas

**Status: Proved conditional.** These are existing independently accepted proofs and their scope-preserving applications, not independent sources of compulsory weight.

### 3.1. Reset spacing and nested clock trim

**Bound Result.** For any $S\subseteq\mathcal A_\ell$ and integer $1\le b\le u$,

```math
W(S\cap[0,b))<\left\lceil\frac b{\ell+1}\right\rceil,\qquad
S\subseteq\mathcal R_\ell\Longrightarrow
W(S\cap[0,b))<\left\lceil\frac b{47}\right\rceil .
\tag{FR04-R1.1}
```

**Proof.** The complete outgoing block has no reset valley in its interior. Consecutive selected sources are therefore separated by at least $R_s\ge\ell+1$, and by 47 on $\mathcal R_\ell$. If $N$ such indices occur in $[0,b)$ with spacing $d$, $(N-1)d\le b-1$ gives $N\le\lceil b/d\rceil$. Each weighs less than one. The nonwrapping count respects the real cyclic seam. Also $e_{u-1}=2+L_{u-1}\ge2$, so $u-1$ is not a reset start. A prefix cut $s\ge b\ge55$ already removes every possible cut source; do not subtract another 56 sources.

For $\tau\ge30$, $\tau<\delta x$, the original clock-prefix estimate and $P_s\le s/3$ imply

```math
W(S\cap\{P_s\le\tau\})\le\frac{3\tau+1}{\Lambda}<3\tau+1,\qquad
S\cap\{s>k+54,\ P_s>\tau\}=S\cap\{P_s>\tau\}.
\tag{FR04-R1.2}
```

Indeed $A_0=1$ and every later $A_t>1$, hence $P_s\le s/3$. Every $s\le k+54\le88$ has $P_s<30$. The prefix estimate follows by telescoping $w_s=3(P_{s+1}-P_s)/\Lambda$ through the last low-clock source, allowing at most its one final increment. This absorbs the old separate early-phase charge on the identical set; it never permits adding two population lower bounds.

### 3.2. Linear price of attained head surplus

For an actual nonroot gap $0<a<b<u$, let $\Gamma=\sum_{j=a}^{b-1}(e_j-1)$ and $J=\max(0,\Gamma-L_a)$.

**Bound Result.**

```math
0<P_b-P_a<\frac47(J+1)+1.
\tag{FR04-R1.3}
```

**Proof.** The actual height recurrence and $z/u>7/12$ give
$L_{a+i}\ge\max(0,\lfloor7i/12\rfloor-J)$. At positive phases,
$1/A_t<2^{-L_t}$. Grouping by $\lfloor7i/12\rfloor$ gives
$3(P_b-P_a)<\lceil12(J+1)/7\rceil+2\sum_{j\ge1}2^{-j}<12(J+1)/7+3$.

For integer $m\ge3$ with $\tau_m=2^{m-1}+30<\delta x$, a source with $P_s>\tau_m$ has its incoming54 after the true head, and

```math
\Gamma_s\ge L_k+7\,2^{m-3}-1.
\tag{FR04-R1.4}
```

The incoming54 clock cost is less than 18 and $P_k\le34/3$, so
$P_{s-54}-P_k>2^{m-1}+2/3>2$. This excludes $J=0$ and (FR04-R1.3), with integrality, yields (FR04-R1.4). The weaker isolated condition $\Delta P>1$ would not suffice to exclude $J=0$. All these head-to-ancestor intervals share $k$; their surpluses cannot be summed across sources.

### 3.3. Same-set chronological near pairs

For one actual nonroot ordered subset $S$ with $W(S)>M$ and $T>0$, let
$q_T=\lfloor(u-1)/T\rfloor$. Keep the edges between consecutive members of this *same* $S$ whose chronological separation is $<T$.

**Bound Result.**

```math
W_{\rm near}>M-1-q_T,\qquad
\exists\mathscr M:\ \sum_{(a,b)\in\mathscr M}w_b>
\frac{M-1-q_T}{2}.
\tag{FR04-R1.5}
```

Here $\mathscr M$ consists of endpoint-distinct edges with pairwise disjoint **closed chronological intervals** $[a,b]$. When the displayed lower is nonnegative,
$|\mathscr M|\ge1+\lfloor(M-1-q_T)/2\rfloor$.

**Proof.** Consecutive gaps telescope to at most $u-1$, so at most $q_T$ are at least $T$. Discard their later sources and the first source, at total weight below $1+q_T$. Partition the remaining edges by the parity of the later endpoint's ordinal in the original ordered $S$. Each parity has disjoint closed intervals; one carries more than half the near weight. Since every $w_b<1$, the cardinality follows. These are actual occupied paths; the argument does not construct a cycle from local words.

The strongest unchanged original all-length exports from NT are kept as support: the base $P>30$, $T=20000$ family has at least **852746** pairs; the same clock conditioning with $m=20$, $T=20000$ has at least **66314**, with both $\Gamma_s\ge L_k+917503$; on ELM's original hard union with $m=10$, $T=4000000$ there are at least **366**, with both $\Gamma_s\ge L_k+895$. Their exact weighted inequalities and proof are [MAPLE04/02, Section 2.3](../../2026-10-12-fr04-MAPLE04-02-work.md), with its unchanged independent receipt. Counts for different clock cuts are not additive.

<a id="fr04-r2"></a>

## FR04-R2 — full-original low-$Q$ cap and high-$Q$ mass

**Status: Proved conditional, FIR-HWX at the ASPEN04/10 independently accepted revision.**
For a complete word with $(r,\ell,Q)$ and $E=r+2\ell+Q$, define

```math
m(E)=2^{\max(0,83-E)},\qquad
h_0=\max\left(0,\ell+Q-\left\lceil\frac{(r+\ell)z}{u}\right\rceil\right),
\quad
C(r,\ell,Q)=\sum_{h=h_0}^{9}2^{-h}2^{\max(0,h+73-E)} .
\tag{FR04-R2.1}
```

An empty height sum is zero. With
$r_0=\max(1,\lceil(2\ell+5Q-29)/3\rceil)$, put

```math
B_\ell=1+
\sum_{Q=0}^{2}\binom{\ell+Q-1}{Q}
\sum_{r=r_0}^{47}\min\{m(r+2\ell+Q),C(r,\ell,Q)\}.
\tag{FR04-R2.2}
```

**Bound Result.**

```math
W(\mathcal A_\ell\cap\{Q\le2\})<B_\ell,\qquad
\begin{cases}
W(\mathcal A_{25}\cap\{Q\ge3\})>\dfrac{21073604627}{8704},\\[1mm]
W(\mathcal A_\ell\cap\{Q\ge3\})>\dfrac{32056005465}{4352},
&26\le\ell\le44 .
\end{cases}
\tag{FR04-R2.3}
```

**Proof.** A full word fixes one residue modulo $2^{E+2}$. Least period and the uniform source interval give the word capacity $m(E)$. At a given height the source-size interval gives at most $2^{\max(0,h+73-E)}$ integers, each of weight less than $2^{-h}$; the actual exit-height relation imposes $h\ge h_0$. Use the minimum of these two upper bounds for the same word, and count the $\binom{\ell+Q-1}{Q}$ ordered positive tails once. The one possible canonical-root exception is charged by the single leading 1, not once per height, word or $Q$.

Direct exact substitution in the displayed finite rational formula gives
$B_{25}=3154352669/512$ and $B_{26}=311340855/256$.
The following analytic estimate establishes the uniform envelope, without using a 44-length enumeration as a proof premise.

For $27\le\ell\le44$, the three minimum renewals for $Q=0,1,2$ are at least 9, 10, 12. Ignore the exit-height restriction and use
$2^{\max(0,h+73-E)}\le1+2^{h+73-E}$.
Writing $S_{10}=1023/512<2$ and extending each geometric tail, the respective renewal sums of $C(r,\ell,Q)$ are bounded above by

```math
39S_{10}+20480,\qquad38S_{10}+5120,\qquad36S_{10}+640 .
```

For example the geometric term at $Q=0$ is
$10\cdot2^{73-2\ell}\sum_{r=9}^{\infty}2^{-r}\le20\cdot2^{73-54-9}=20480$;
the other two follow with $Q=1,2$ and minimum renewal 10, 12.
The word multiplicities are at most $1,44,990$, so

```math
B_\ell<1+37351S_{10}+879360<954063
<\frac{311340855}{256}=B_{26}.
\tag{FR04-R2.4}
```

This proves $B_\ell\le B_{26}$ on the full claimed 26–44 range, with equality only needed at 26. Subtract the two fixed bounds from (FR04-C4). At 24, direct substitution gives $B_{24}=21189784527/512>F$, so this argument does not force high $Q$ there. The extra successive-monotonicity assertion failed at 30 to 31 and remains superseded; it is not used in this proof.

**Compute Support.** The fixed substitutions in (FR04-R2.2), and an independent replay of all 44 rows, are preserved with FIR04/13 and the preregistered ASPEN04/09–10 audit, linked in the frozen [source/review register](../../2026-10-12-fr04-MAPLE04-09-prop.md#12-source-map-independent-review-and-integration-receipt). The original source used that finite replay for its uniform envelope; (FR04-R2.4) supplies the analytic envelope derivation for this result. The fixed 25/26 arithmetic is directly checkable in the fully stated finite rational formula. No new run, exceptional computational certificate or empirical promotion is asserted.

**Scope.** This is the full **original** source cap, not FR03's separate missed-capture sum and not an intersection with H7, H8 or a captured source set. Its decision-changing new domain is length 25; it leaves 1–24 live.

### 4.1. Strongest-prior clarification: the reviewed FW2 formula

[ASH04/11 FW2](../../2026-10-12-fr04-ASH04-11-work.md), blob `bc52ab0222b6805b4a69a7a9e4fde1ce1b21200d`, already has independent acceptance in [FIR04/12](../../2026-10-12-fr04-FIR04-12-rev.md), blob `cbb6f9190e481bfa67cfb25f9c1064242b86f684`. A later “pending” status does not erase that unchanged-source review. Its whole-original low-$Q$ upper is
$\widehat B_\ell=\sum_{Q=0}^2\binom{\ell+Q-1}{Q}\sum_{r=r_0}^{47}m(E)$,
without HWX's extra root unit. The full HWX formula is strictly smaller on the identical domain; comparing only coarse uniform exports can hide that relationship.

To account for the root unit, every HWX summand is at most its FW2 summand, and the following saving exceeds 1. For $\ell\ge10$, choose $Q=2$ and
$r=r_0=\lceil(2\ell-19)/3\rceil\le(2\ell-17)/3$. Since $z/u<3/5$,
$\lceil(r+\ell)z/u\rceil\le\ell-3$, hence $h_0\ge5$.
At each $h\le9$, $2^{\max(0,h+73-E)}\le m(E)$, so
$C(r,\ell,2)\le(31/512)m(E)$. There are
$\binom{\ell+1}{2}\ge55$ words at this one label, saving at least
$55(481/512)m(E)>1$.
For $1\le\ell\le9$, use the permitted $Q=0,r=1,E=1+2\ell\le19$ label:
$C\le10\cdot2^{73-E}=(10/1024)m(E)$, which already saves more than 1 on one word. Thus $B_\ell<\widehat B_\ell$ for all $1\le\ell\le44$.

This is a bound comparison on the same full-original source and cone, not an additional compulsory population. Only FW2's same-domain **weighted** formula and its weaker original high-$Q$ weighted consequences are absorbed by the full HWX formula. Retain FW2's independently accepted **raw cardinality bound** and its $m(E)$ infrastructure: a smaller weighted upper does not itself improve an unweighted count. Its separately hard-filtered weighted consequence keeps the established HC3 comparison. The [independent owner-disposition and FW2 audit](../../2026-10-12-fr04-MAPLE04-08-files/reviews/owner-dispositions-fw2.md), blob `db5fbc877b23d400737b0298eae4136b942e0bc8`, checks this comparison and scope. No fixed-value table or new numerical run is required for this comparison.

<a id="fr04-r3"></a>

## FR04-R3 — all-length hard forks and attained head refinements

**Status: Proved conditional, reusing independently accepted ELM-B1/BIRCH-G12 and the new independent ELM-HF11 audit.**
Let
$\mathcal H_\ell=\mathcal A_\ell\cap(\{h\le6\}\cup\{\text{mixed}\}\cup\{G\le11\})$.
The reviewed same-original-source complement gives
$W(\mathcal H_\ell)>39975191/1088$.
Remove only its cut sources and partition the rest into
$\mathcal P_\ell=\{h\le6\text{ or }G\le11\}$ and its high/mixed complement
$\mathcal M_\ell$.

**Bound Result.** For every one selected $\ell\in1..44$, either four endpoint-disjoint $q$-inversion pairs in $\mathcal M_\ell$ share the same earlier full label
$(h,\chi,r,\ell,Q,C)$, or

```math
W(\mathcal P_\ell)>
\frac{39975191}{1088}-56-\frac{9888767}{512}
=\frac{151205065}{8704}>17371.
\tag{FR04-R3.1}
```

Here $C=U_{s+r+\ell}-U_s$ is the actual mechanical increment in the earlier full label. “$q$-inversion” means $a<b$ but $q_a>q_b$, in the same height and source cell.

**Proof of the imported fork.** ELM-B1's same-bridge physical upper gives the single hard union. BIRCH-G12 applies its source-internal inversion matching to high/mixed sources with $G\ge12$. The noncapture original cone admits at most 752 earlier $(r,Q)$ labels, and $C$ has at most two values. The subset-stable unmatched chain upper and three possible high heights give
$W(\mathcal M)<(907337+672\cdot752)(2^{-7}+2^{-8}+2^{-9})
=9888767/512$ if there are not four common-earlier-label matched edges. Subtract that upper and at most 56 cut-source weights once. The exact cone injection and original all-positive complement are the imported proof lemmas, with BIRCH18/MAPLE03 and ELM02/BIRCH10 independent source receipts. This transfer uses no capture.

Now define the late set
$\mathcal H_\ell^{11}=\mathcal H_\ell\cap\{s\ge27783\}$ and its same low/high partition $\mathcal P_\ell^{11},\mathcal M_\ell^{11}$.

**Bound Result.** Either there are four such high/mixed common-earlier-label inversions with **all eight endpoints** satisfying $\Gamma\ge11$, or

```math
W(\mathcal P_\ell^{11})>
\begin{cases}
30776521/8704>3535,&1\le\ell\le44,\\
133083337/8704>15289,&12\le\ell\le44.
\end{cases}
\tag{FR04-R3.2}
```

Every source in the low branch also satisfies $\Gamma\ge11$. Conditional on that low branch, there is a closed-interval-disjoint matching of at least 393 pairs of span $<50000000$ in the first case, or at least 4207 of span $<20000000$ in the second case.

**Proof of the new attained refinement.** The positive-odd-path duration lemma gives
$d+1\le\log_2(H+1)\sum_{j=0}^{\Gamma}(\log_2 3)^j$. If $\Gamma\le10$,
$d+1<95\sum_{j=0}^{10}(8/5)^j=162281022873/5859375<27696$.
For the actual head-to-incoming-ancestor path, $d+1=s-53-k\ge s-87\ge27696$ at $s\ge27783$, a contradiction. Thus $\Gamma\ge11$.
Spacing (FR04-R1.1) charges at most $\lceil27783/(\ell+1)\rceil\le13892$ early source units, improving to 2138 when $\ell\ge12$. The noncut condition is then automatic. Apply the *same subset-stable* G12 upper to $\mathcal M_\ell^{11}$ and subtract once. Formula (FR04-R1.5), with $q_T=2750$ or 6876, gives matching weights $>392$ or $>4206$ and the stated counts.

### 5.1. Latest clock-trim refinement: WILLOW-HF13 on the same hard union

**Status: Proved conditional, independently audited for this assembly at WILLOW04/09 HF13/r1.**

Set $\mathcal H_\ell^{13}=\mathcal H_\ell\cap\{P_s>38\}$ and split it into the same low/small-$G$ part $\mathcal P_\ell^{13}$ and high/mixed complement $\mathcal M_\ell^{13}$.
By (FR04-R1.2), this single clock cut costs less than 115 and gives $s>114>k+54$; the retained set is noncut. Formula (FR04-R1.4) at integer $m=4$ gives every retained source $\Gamma_s\ge L_k+13$.

**Bound Result.** Either four endpoint-disjoint high/mixed $q$-inversion pairs share one earlier full label, with all eight sources in $\mathcal H_\ell^{13}$, or

```math
W(\mathcal P_\ell^{13})>
\frac{39975191}{1088}-115-\frac{9888767}{512}
=\frac{150691529}{8704}>17312 .
\tag{FR04-R3.3}
```

In the low branch, (FR04-R1.5) with $T=20000000$ gives a closed-interval-disjoint matching of later weight $>90834121/17408$, hence at least 5218 actual pairs, both endpoints in $\mathcal P_\ell^{13}$ and both $\Gamma\ge L_k+13$.
The proof applies the same subset-stable G12 upper to this actual $\mathcal M_\ell^{13}$; neither an extra early 89 nor cut 56 loss is charged. The exact matching lower is $(150691529/8704-6877)/2$. This is a same-source corollary of the already reviewed lemmas, not a new budget.

**Scope.** For $\ell\le11$ each low branch remains the union $h\le6$ **or** $G\le11$; a pair's two endpoints need not take the same arm. For $\ell\ge12$ it is genuinely $h\le6$. The high $q$-inversion matchings need not have disjoint chronological intervals. Their uncaptured reset ordering is only $a<v_a\le b$; no captured singleton, image-cell separation or strong outgoing absolute fingerprint is imported. HF13 gives the stronger head/mass conclusion but does not supply HF11's distinct $s\ge27783$ predicate. The untrimmed (FR04-R3.1) remains useful under its weaker head hypotheses. These three actual-source restrictions are not additive resources.

<a id="fr04-r4"></a>

## FR04-R4 — H7 bounded-history GNP, including the identical-set S47 refinement

**Status: GNP1–6 Proved conditional and independently accepted in MAPLE04/05. GNP6-S47 is a changed source-preserving numerical refinement, separately reviewed for this assembly.**
For an actual $\ell\in27..44$, define the single original set

```math
\mathcal D_\ell=
\{s\in\mathcal R_\ell:H_7(s),\ Q_s\ge3,\ s\ge80000,\ C_s^-\le2000000\}.
\tag{FR04-R4.1}
```

Every member is captured and satisfies $\Gamma_s\ge13$, retains its true complete outgoing word/image and literal incoming54, and has $X_s=b(\mathbf f_s)=c(\mathbf g_s)$. The accepted HC3 actual-head cutoff supplies $\Gamma\ge13$; outgoing absolute equality follows from capture, or from $\ell+Q\ge35$ uniformly on 32..44. Both fingerprints constrain one integer.

**Bound Result.** The unchanged reviewed all-domain lower is

```math
W(\mathcal D_\ell)>262682,\quad
\exists\mathscr M_{600000}^{D}:\quad
\sum w_b>16734,\quad |\mathscr M_{600000}^{D}|\ge16735
\qquad(27\le\ell\le44).
\tag{FR04-R4.2}
```

The new same-set S47 refinement gives

```math
W(\mathcal D_\ell)>1753171,\quad
\exists\mathscr M_{90000}^{D}:\quad
\sum w_b>\frac{225081}{2},\quad
|\mathscr M_{90000}^{D}|\ge112541
\qquad(32\le\ell\le44).
\tag{FR04-R4.3}
```

Each displayed matching has both endpoints in the identical $\mathcal D_\ell$, endpoint-distinct and disjoint closed chronological intervals of span below its subscript.

**Proof.** In any 54 consecutive cyclic endpoint positions, spacing at least $\ell+1\ge28$ permits at most two selected sources. Therefore

```math
\sum_{s\in\mathcal A_\ell}C_s^-\le2z=160897498610,\qquad
\#\{s\in\mathcal A_\ell:C_s^->2000000\}\le
\left\lfloor\frac{2z}{2000001}\right\rfloor=80448.
\tag{FR04-R4.4}
```

Deleting those source weights once from HC3's same-set
$W(\mathcal R_\ell\cap H_7\cap\{Q\ge3,s\ge80000\})>343130$
gives (FR04-R4.2), using $q_{600000}=229213$ and (FR04-R1.5).

For the stronger 32..44 case, start with the same
$\mathcal C_\ell=\mathcal R_\ell\cap H_7$. Its reviewed original-source lower is
$F-991-T_\ell-U_\ell$, where $T_\ell$ is the adopted FR03 missed-capture sum and
$U_\ell=\lfloor80940545457/(62+\ell)\rfloor/128$. The exceptional face is empty here. The three safe source lower bounds and captured low-$Q$ word deletion bounds are:

| Selected length | $W(\mathcal C_\ell)$ strictly exceeds | Upper low-$Q$ word count | Subtract early captured sources |
|---|---:|---:|---:|
| 32 | 1853870 | $36+34(32)+33\binom{33}{2}=18548$ | 1703 |
| 33 | 1923993 | 19109 | 1703 |
| 34–44 | 1993993 | $35+34(44)+32\binom{45}{2}=33211$ | 1703 |

The input uses $T_{32}=35/2$, $\lfloor80940545457/94\rfloor=861069632$; for 33, $T_{33}<1,U_{33}<6657000$; for 34..44, $T_\ell<1,U_\ell<6587000$. At 33 the low-$Q$ count is $35+34(33)+32\binom{34}{2}=19109$. All word counts follow the original cone and captured full-word singleton. The early deletion is $\lceil80000/47\rceil=1703$ by (FR04-R1.1). It **replaces the entire old phase charge**; no old 18000 or 62000 loss is added.

The three remaining source lower bounds are 1833619, 1903181 and 1959079. The weakest is 1833619. Deleting the same $C^->2000000$ subset in (FR04-R4.4) gives $1753171$. At $T=90000$, $q_T=1528089$, so (FR04-R1.5) gives near-later weight $>225081$ and (FR04-R4.3). This is precisely ELM04/12 S47's join on ASH's old $\mathcal D_\ell$, not a new independently sampled population.

**Prior disposition.** The reviewed GNP6 lower $W(D)>1674874$, matching weight $>73392$ and count at least 73393 remain true and are quantitatively absorbed by (FR04-R4.3) on the identical 32..44 set. The board's target upper **$\le73392$ remains sufficient**, but the weaker upper $\le225081/2$ would now suffice if uniform coverage and the upper were proved. Formula (FR04-R4.2) is still the retained broader H7 domain at 27..31. None of these statements covers 1..26 or proves the target upper.

<a id="fr04-r5"></a>

## FR04-R5 — H8 CB10 synchronized maps and a separate short-pair corollary

**Status: Proved conditional, independently accepted at ELM04/10's exact revision with the comparison correction below. The new MAPLE04 CB10-CN/r1 join has separate independent acceptance.**
For $\ell\in27..44$, define

```math
\mathcal V_\ell=
\{s\in\mathcal R_\ell:H_8(s),\ s\ge8000000,\ Q_s\ge3,\ C_s^-\le300000\}.
\tag{FR04-R5.1}
```

**Bound Result.** Every member has both absolute fingerprints and $\Gamma_s\ge4366623$, and

```math
W(\mathcal V_\ell)>3269110.
\tag{FR04-R5.2}
```

There exist **ten endpoint-disjoint $q$-inversion pairs** whose twenty source endpoints are in $\mathcal V_\ell$, with a common height/cell and one common **earlier** full label $(h,\chi,r,\ell,Q,C)$. The ten true earlier reset images are strictly between their corresponding endpoints, outside that common height/cell, and are distinct. Thus there are **thirty distinct actual indexed odd states**. The ten earlier literal outgoing words are distinct although their actual-input reset map $F_{R,G}$ is common. The later endpoints need not share the earlier $(r,Q,C)$ label.

There is also a generally different matching

```math
\exists\mathscr M_{90000}^{V}:\qquad
\sum_{(a,b)\in\mathscr M_{90000}^{V}}w_b>870510,\qquad
|\mathscr M_{90000}^{V}|\ge870511,
\tag{FR04-R5.3}
```

with both endpoints in $\mathcal V_\ell$, disjoint closed chronological intervals and span $<90000$. This second matching has **no forced common height/cell, $q$-inversion or common earlier label**. Its H8 predicate holds pointwise.

**Proof of the source and synchronized carrier.** The independently accepted SPRUCE-CXM H8 source lower is
$W(\mathcal R_\ell\cap H_8)>8732286107/2176>4012999$.
Use three upper bounds on the union of deleted sources: the captured prefix
$\lceil8000000/47\rceil=170213$, low-$Q$ captured words
$39+38(44)+36(990)=37351$, and the actual two-window incidence upper
$2z/300000<536325$ for high $C^-$. Subtract once to obtain (FR04-R5.2).
At each retained source, (FR04-C6) gives
$\Gamma_s\ge\lfloor7(8000000)/12\rfloor-34-9-300000=4366623$.
The same physical head and incoming word supply that identity; no new head bridge is constructed.

Captured $R\ge47$ and the cone give at most

```math
n_\ell^{\ge3}=
\sum_{R=47}^{47+\ell}
\max\left(0,\left\lfloor\frac{3R+29}{5}\right\rfloor-\ell-2\right)
\le356
\tag{FR04-R5.4}
```

possible earlier $(r,Q)$ labels. At 27 the five blocks of five terms sum to
$29+44+59+74+89$, with last three $20+20+21$, giving 356.
On increasing $\ell$, at least 24 formerly positive terms lose one while the new term is at most 20, so the count decreases through 44. This is an analytic inventory, not a promotion of a finite experiment.

Within $\mathcal V_\ell$'s own height/cell groups, the reviewed subset-stable unmatched weight is $<907337\,S_{10}$, where $S_{10}=1023/512$.
If every full earlier label occurred on at most nine matched inversion edges, matched weight would be at most $224\cdot9\cdot356\,S_{10}$. Consequently

```math
W(\mathcal V_\ell)
<(907337+224\cdot9\cdot356)S_{10}
<3250066<3269110,
\tag{FR04-R5.5}
```

a contradiction. Here 224 accounts for 56 cells, at most two values of $C$ and two endpoints; heights are charged by their one actual $S_{10}$ weight. CIS image separation gives strict $a<v_a<b$ for these same-cell pairs, and fixed $R$ makes the ten image phases distinct. Their common source height/cell excludes equality to any of the twenty source phases. Least period gives thirty different states.

**Proof of the changed near-pair join.** Apply (FR04-R1.5) to $\mathcal V_\ell$ itself with $T=90000$:
$3269110-1-1528089=1741020$. Half gives (FR04-R5.3). This retains every individual endpoint condition, but it is a different matching from the ten synchronized inversions. Its earlier reset can touch the later source, $a<v_a\le b$, and assigned incoming/outgoing neighborhoods may overlap.

**Correct strongest-prior comparison.** ASH-J uses H8, exactly as (FR04-R5.1), not H7. At 28..44, its original definition has the same capture, clock and exceptional-face conditions and $C^-\le300000$, but only $s\ge1785000$ and no added $Q\ge3$. Hence $\mathcal V_\ell\subseteq\mathcal J_\ell$ there. CB10 implies J's weaker **core** mass $>2592930$, five-pair and fifteen-state conclusion on that overlap; those core claims are absorbed. This does not certify or absorb separate AM39 alternative histories, the larger unfiltered OC39 carrier or every OC39 length range. HC3/GNP use H7 and other cutoffs, so they are not absorbed by the larger H8 numeric count. In particular neither $V\subseteq D$ nor $D\subseteq V$ follows from these definitions.

<a id="fr04-r6"></a>

## FR04-R6 — same-height/cell actual returns, including length 25

**Status: Proved conditional, ASPEN-CELLPAIR/r1 independently accepted with the RET.2 and capacity-interface repairs below.**
Choose exactly one actual subset $B$ and its bound $W(B)>M$ from:
$\mathcal A_\ell$ on 1..44 with $M=F$; the single $\mathcal H_\ell$ on 1..44 with $M=39975191/1088$; the original high-$Q$ subset at 25 or 26..44 with its respective (FR04-R2.3) bound. For integer $m\ge3$, let $B_m=B\cap\{s>k+54,P_s>\tau_m\}$, $\tau_m=2^{m-1}+30<\delta x$.

Partition the **same $B_m$** by actual height $h=0,\ldots,9$ and source cell $\chi$, and keep chronological neighboring pairs within each group at span $<T$. Put

```math
S_{10}=\frac{1023}{512},\qquad
L=M-\left[90+3\tau_m+56S_{10}\left(1+\left\lfloor\frac{u-1}{T}\right\rfloor\right)\right].
\tag{FR04-R6.1}
```

**Bound Result.** If $L>0$, one height/cell and one ordinal parity give a family with

```math
\sum_{(a,b)\in\mathscr M}w_b>\frac{L}{1120},\qquad
|\mathscr M|\ge1+\left\lfloor\frac{L}{1120}\right\rfloor,\qquad
0<b-a<T,\qquad \Gamma_a,\Gamma_b\ge L_k+7\,2^{m-3}-1 .
\tag{FR04-R6.2}
```

The family has endpoint-distinct and pairwise disjoint closed intervals, and

```math
\left|\log_2(X_b/X_a)\right|
<\frac{d_{\max}+1/4}{u}<\frac1{50}+\frac1{4u}.
\tag{FR04-R6.3}
```

**Proof.** The original CELLPAIR proof uses the safe combined early/clock deletion $90+3\tau_m$ on $B$. The separate early part is already contained in the clock prefix by (FR04-R1.2), so that conservative number stays valid; this result keeps the published table unchanged rather than creating a marginal revised row.

In each height/cell group, at most one source lacks a predecessor and at most $q_T$ later sources have predecessor gap at least $T$. Each lost weight is $<2^{-h}$. Summing over the 56 cells and ten heights costs less than $56S_{10}(1+q_T)$. Partition the retained edges by their original group ordinal parity; there are at most $2\cdot10\cdot56=1120$ such classes. One has weight $>L/1120$ and disjoint closed intervals. All its sources remain in $B_m$, so (FR04-R1.4) applies at both endpoints.

For a same-height, same-cell pair, use (FR04-C3):

```math
\log_2(X_b/X_a)
=\frac{q_b-q_a}{u}-\frac{(b-a)\log_2\Lambda}{u}
+\log_2\frac{x+P_b}{x+P_a}.
\tag{FR04-R6.4}
```

The last term lies in $(0,\log_2\Lambda)$ and the preceding term in $(-\log_2\Lambda,0)$. Their sum has absolute value below $\log_2\Lambda<1/(4u)$. The cell difference is below $d_{\max}$. This proves (FR04-R6.3). The phase-cell width bounds endpoint amplitude; it does not itself bound chronological duration or the intervening excursion.

The unchanged exact exports of (FR04-R6.1–3) are:

| Same original subset and selected length | $m$; $\tau_m$ | $T$ | Strict near-later lower $L$ | Minimum pairs in one height/cell | Both actual head surpluses |
|---|---|---:|---:|---:|---|
| Full original, 1–44 | 20; 524318 | 4000000 | $3440044857/1088$ | **2824** | $\Gamma\ge L_k+917503$ |
| One hard union, 1–44 | 10; 542 | 1000000000 | $21308477/1088$ | **18** | $\Gamma\ge L_k+895$ |
| Full-original $Q\ge3$, 25 | 19; 262174 | 20000000 | $7529450987/8704$ | **773** | $\Gamma\ge L_k+458751$ |
| Same length-25 subset, stronger clock cut | 20; 524318 | 20000000 | $684346859/8704$ | **71** | $\Gamma\ge L_k+917503$ |
| Full-original $Q\ge3$, 26–44 | 20; 524318 | 4000000 | $8467384893/4352$ | **1738** | $\Gamma\ge L_k+917503$ |

For each row the matching weight is **$>L/1120$**, not $>L$. Every cutoff is below the standing $B_*<\delta x$. Direct rational substitution and integer quotient/remainder checks are recorded in the independent receipt. The earlier OAK-J6 same-cell family of at least **4228** pairs at $T=4000000$, without these high clock labels, remains valid on its broader original head-interior population; the receipt independently accepts that packing/amplitude comparison. Its greater raw count and the conditioned rows above have different hypotheses and are not summed.

**Scope.** All five rows are conditional necessities, with potentially different witnesses. The two length-25 cuts are nested populations, not two independent supplies of mass. Same cell does not imply the same literal incoming54 word; distinct actual endpoints have distinct such words by (FR04-C7)'s incoming argument. The full-original high-$Q$ rows do not automatically inherit capture, H7/H8, common reset label, $q$-inversion or an outgoing absolute singleton at length 25. Lengths 1–24 keep the first two rows. The adjective “sharp” is not promoted as a matching-optimality claim.

<a id="fr04-r7"></a>

## FR04-R7 — exact attained-pair interface and conditional capacity reduction

**Status: Proved conditional as a sufficient reduction, based on adopted FR03-R6 and independently accepted GNP3–5. No numerical capacity upper is asserted.**
### 9.1. The word equation and the covered/uncovered split

For an actual pair $a<b$, set $d=b-a$, $E=\sum_{t=a}^{b-1}e_t$ and define **local** prefix exponents $p_i=\sum_{t=a}^{a+i-1}e_t$, $0\le i\le d$.

```math
p_0=0,\quad p_d=E,\quad p_{i+1}-p_i=e_{a+i}\ge1,\qquad
2^E X_b-3^dX_a
=\sum_{i=0}^{d-1}3^{d-1-i}2^{p_i}.
\tag{FR04-R7.1}
```

**Proof.** Iterating $2^{e_t}X_{t+1}=3X_t+1$ gives one affine term for each actual edge; clearing the product $2^E$ assigns that term its earlier prefix power $2^{p_i}$ and remaining $3$-power $3^{d-1-i}$. This is the consistent local-index repair of ASPEN04/12 RET.2, whose display mixed absolute and local indices. Peer historical bytes are not rewritten.

When $L_a=L_b$, the same actual height equation also gives

```math
E=d+U_b-U_a,\qquad \sum_{t=a}^{b-1}(e_t-1)=U_b-U_a.
\tag{FR04-R7.2}
```

Equation (FR04-R7.1) is used with a complete word, its strictly positive odd intermediate states, actual exponents, indexed canonical heights, physical floor, reset markers and assigned incoming/outgoing words. The endpoint scalar equation alone is not a sufficient substitute for these gates.

Let $v=a+R_a\le b$ be the earlier actual next reset and $t=b-54$ the later oldest incoming ancestor. If $t\le v$, the prescribed earlier outgoing and later incoming words cover $[a,b)$. Their overlaps must agree. If $t<a$, the extra portion $[t,a)$ also lies in the earlier incoming54 and must agree there. The fixed full word is then checked by exact odd successors from $X_a$ to the assigned $X_b$.

If $t>v$, the unobserved middle is exactly $[v,t)$, between fixed actual endpoint integers, with one specified length and exponent budget. Apply the attained-word criterion there, not a formal height hull. This split is exhaustive and preserves one root/head and the true packet data.

For a covered junction, the later incoming54 is mixed: if $v<b$, its window contains the true next-reset exponent $e_v=1$; if $v=b$, it contains the earlier word's last exponent-one edge at $b-\ell-1$, since $\ell+1\le45$. A later all-positive incoming word therefore requires an uncovered middle. The converse is not asserted.

### 9.2. The maximum later-weight objective, with target coverage first

For every licensed numerical root $x$, actual admissible head and one claimed selected length, let $\mathscr E$ be a finite outer relation of candidate pairs and their word/state labels. Prove that **every actual pair needed by the chosen theorem** occurs in $\mathscr E$ with its same chronological endpoints, original weights, numerical source integers, root/head, source predicates, literal incoming54 and complete outgoing words, true image markers and attained-gap data. Candidate relaxation is allowed only with this proved inclusion.

Define

```math
\operatorname{Cap}(\mathscr E)=
\max_{\substack{\mathscr M\subseteq\mathscr E\\
\text{distinct endpoint phases; disjoint closed intervals}}}
\sum_{(a,b)\in\mathscr M}w_b .
\tag{FR04-R7.3}
```

All alternative labels at one chronological source phase count as that same endpoint for matching capacity. Each edge uses its one assigned later canonical weight from the same root and height/phase label. An outer relation can allow mutually incompatible candidate edges and still bound the actual family from above; it cannot discard an actual edge because a different outer candidate appears earlier.

**Bound Result / conditional exclusion test.** A uniform upper at one of the following thresholds contradicts the corresponding strict compulsory lower:

| Target-covered carrier | Actual selected-length domain | Required uniform upper on (FR04-R7.3) |
|---|---|---:|
| H7 $D$, $T=600000$ | 27–44 | $\le16734$ |
| H7 $D$, old reviewed GNP6, $T=90000$ | 32–44 | $\le73392$ remains sufficient |
| **Identical H7 $D$, S47**, $T=90000$ | **32–44** | **$\le225081/2$** |
| H8 $V$, CB10-CN, $T=90000$ | 27–44 | $\le870510$ |
| CELLPAIR original high-$Q$, $m=19,T=20000000$ | 25 | $\le7529450987/9748480$ |
| CELLPAIR original high-$Q$, $m=20,T=4000000$ | 26–44 | $\le8467384893/4874240$ |

For a per-height/cell CELLPAIR relation the target coverage and upper must hold **uniformly over every possible selected height/cell**, as well as every licensed numerical root/head and claimed length. The same principle applies to any other partition introduced by a future certificate. One favored fiber does not cover the theorem's existential choice.

**Proof of the reduction.** Fix a hypothetical genuine cycle in a claimed case. Its necessary theorem supplies an actual matching of weight strictly above the corresponding threshold. By proved coverage, that same family is admissible in (FR04-R7.3), so $\operatorname{Cap}$ is at least its weight. A uniform upper at or below the threshold is contradictory. This implication is independently reviewable without pretending that the upper exists.

**Scope.** The objective is the **maximum later-endpoint canonical weight**, not an arbitrary maximal matching, not the unhalved near-later total and not merely cardinality. A cardinality bound by the same integer would be a stronger sufficient condition; no such count bound follows from a weight upper. Exact source decoding or degree one of the true successor graph does not bound the number or total weight of occupied source phases. Every threshold above remains an open upper-bound obligation. Even completing the 32–44 case alone leaves 1–31 live.

<a id="fr04-r8"></a>

## FR04-R8 — retained method limits and exact residual payload

**Status: Proved conditional.** The analytic duration and per-tuple facts below retain the accepted MAPLE04/06 scopes.
### 10.1. Duration screens: prune the automatic closure route

For an actual positive odd path with initial $Y$, length $d$ and surplus $J$, the reviewed OAK duration lemma is
$d+1\le\log_2(Y+1)\sum_{j=0}^{J}(\log_2 3)^j$.
BIRCH-D40 proves that this screen is automatic under the adopted physical floor when the terminal absolute height is at most 40, or in its more general version when the terminal-minus-initial canonical height is at most 40. It therefore cannot reject the selected source/image spans merely by relabeling the endpoints; selected source heights are at most 9 and true reset images have height at most 37.

For the GNP uncovered middle $[v,t)$, the relevant surplus is

```math
J_*=U_b-U_a+h_a-h_b-(\ell+Q_a)-C_b^-.
\tag{FR04-R8.1}
```

The later oldest ancestor may be high, so D40's low-terminal premise cannot be transferred automatically to every such middle. Nevertheless, if $d_*<90000$ and $J_*\ge14$,

```math
\log_2(X_v+1)\sum_{j=0}^{J_*}(\log_2 3)^j
>71\sum_{j=0}^{14}(\log_2 3)^j
>\frac{1847065}{16}>90000\ge d_*+1
\tag{FR04-R8.2}
```

where integral $d_*<90000$ gives $d_*+1\le90000$. Thus the duration upper is automatic in that large-surplus slice. Only $0\le J_*\le13$ can retain additional duration-screen content. No compulsory original mass or matching weight has been forced into that residual slice.

### 10.2. SC1: exact per-tuple compression, not an aggregate upper

For positive odd integer endpoints $Y,V>1$ and integers $d,J\ge0$, set $E=d+J$; the physical-floor application also requires $Y,V\ge2^{71}$. For such $Y$, the maximal consecutive exponent-one run length is
$r(Y)=\nu_2(Y+1)-1$, with exact $q$-step map
$F_q(Y)=3^q(Y+1)/2^q-1$ for integers $0\le q\le r(Y)$. A path with surplus budget $J$ has at most $J$ edges of exponent at least two, so exact checking of one fixed $(Y,V,d,E=d+J)$ uses at most $J+1$ maximal-one-run batches and $J$ non-one exponent events. Check the endpoint and budget; reject before a further non-one query when the remaining budget is zero. Each run and event must preserve the indexed canonical heights and physical floor. At $J\le13$ this is at most 14 batches and 13 events.

As a transparent special case $J=1$ and integer $d\ge1$, there is one exponent-two edge after integer $0\le r<d$ exponent-one steps, and the exact endpoint relation is

```math
2^{d+1}(V+1)-3^d(Y+1)
=2^{r+1}3^{d-r-1}.
\tag{FR04-R8.3}
```

This follows by composing the two exponent-one blocks with that single exponent-two transition. It is an implementation-level consequence of the original attained-word recurrence; it is neither a new occupation invariant nor an implemented/tested search in this invocation.



The 2026-10-14 supplement adopts two principal conditional interfaces
(FR04-R9/R10). FR04-R11–R14 are supporting analytic method/comparison lemmas,
carried as dependent scope guards rather than independent closing mechanisms.
Legacy draft labels FRC15-R1 through FRC15-R6 correspond respectively to FR04-R9 through FR04-R14.

## Supplemental common context for FR04-R9–R14

### C1. One hypothetical cycle and one original selection

Unless a statement explicitly substitutes a finite-local observation class, fix one hypothetical positive odd Collatz cycle of **least odd period** u, one licensed canonical numerical root/head, and the adopted FR04 context:

```math
\begin{gathered}
(n,u,z)=(217976794617,137528045312,80448749305),\quad n=u+z,\quad \gcd(u,z)=1,\\
D=2^n-3^u>0,\quad \Lambda=2^n/3^u=1+\delta,\quad 0<\delta<2^{-40},\\
\lambda=\log_2\Lambda,\quad 0<u\lambda<1/4,\quad \beta=z/u<3/5,\quad \theta=\log_2(3/2)=\beta-\lambda/u,\\
2^{71}+3\le x=X_0=X_u<2^{75},\quad x\in\mathbb Z_{\mathrm{odd}},\quad
\min_tX_t\ge2^{71},\quad \delta x>21218888209/10.
\end{gathered}
\tag{FR04-SC1}
```

All licensed numerical roots and all sixteen S129 **head classes** remain quantified; no factor of sixteen counts numerical roots. The root is not assumed to be the minimum. Set

```math
\begin{gathered}
U_t=\lfloor tz/u\rfloor,\quad q_t=[tz]_u,\quad B_t=t+U_t-L_t,\quad
L_0=L_u=0,\quad L_t\ge0,\\
e_t=B_{t+1}-B_t\ge1,\quad 2^{e_t}X_{t+1}=3X_t+1,\quad \sum_{t=0}^{u-1}(e_t-1)=z,\\
A_t=3^t2^{-B_t}=2^{L_t+q_t/u}\Lambda^{-t/u},\quad
P_t=X_t/A_t-x,\quad P_{t+1}-P_t=(3A_t)^{-1},\\
P_0=0,\quad P_u=\delta x,\quad w_t=(\Lambda A_t)^{-1},\quad
\widehat w_t=\Lambda w_t=A_t^{-1},\quad W(S)=\sum_{t\in S}w_t,\\
W([0,u))=3\delta x/\Lambda,\quad w_0=\Lambda^{-1},\quad w_u=1,\quad
w_{t+1}/w_t=2^{e_t}/3.
\end{gathered}
\tag{FR04-SC2}
```

The endpoint u is not an additional selected source or a charged phase in [0,u). Nonroot weights satisfy 0<w_t<2^{-L_t}<=1. Original ARR selection supplies **one actually selected** length ell in 1–44 and its unchanged population A_ell:

```math
W(\mathcal A_\ell)>F:=145893750/17.
\tag{FR04-SC3}
```

Membership in this original selection is a hypothesis, not the definition “all locally feasible packets.” An actual selected source s is a reset, with e_s=1 and e_{s-1}>=2. Its complete outgoing word and true first following reset are

```math
\begin{gathered}
h_s=L_s\in\{0,\ldots,9\},\quad 1\le r_s\le47,\quad
\mathbf g_s=(1^{r_s},2+d_1,\ldots,2+d_\ell),\quad Q_s=\sum d_i\ge0,\\
R_s=r_s+\ell,\quad G_s=\ell+Q_s,\quad E_s=r_s+2\ell+Q_s,\quad
2\ell+5Q_s\le3r_s+29,\\
v_s=s+R_s\le u,\quad X_{v_s}\equiv3\pmod4.
\end{gathered}
\tag{FR04-SC4}
```

No selected cone, height or length bound is imposed on other actual primitive reset blocks. The connector between selected sources is its entire actual heterogeneous sequence of intervening reset blocks, including blocks outside any conditioned source subset.

### C2. Imported source, word and matching foundations

**Imported proved conditional:** [adopted FR04-C1–C9 and FR04-R9–R8](FR04-results.md), blob `3988c46c2bdae0fe2d7d2d80fe6739b837264c0b`, with its FR03/FR02 imports. In particular:

The 56 strict source-oriented cells have cut residues {[-z]_u,0,[z]_u,...,[54z]_u} and maximum width d=2688674476. Literal incoming54 exponents are not determined by a mechanical cell. At each actual selected source the literal incoming word f_s pins X_s=b(f_s) modulo 3^54 because X_s<2^85+2^45<3^54. The outgoing reset cylinder pins X_s absolutely when E_s>=h_s+75; that condition is not assumed throughout length25.

For any specified positive exponent word e of length m, p_j=sum_{i<j}e_i, E=p_m and

```math
C(e)=\sum_{j=0}^{m-1}3^{m-1-j}2^{p_j},\qquad
2^E X_{a+m}=3^mX_a+C(e).
\tag{FR04-SC5}
```

The exact odd-terminal cylinder is modulo 2^(E+1), whereas an actual terminal reset marker X_{a+m}=3 mod4 uses modulo 2^(E+2). These markers are not interchangeable. Actual positive odd word attainment and intermediate indexed legality remain necessary in the genuine cycle.

The adopted CELLPAIR lemma is **subset-stable**. For an actual B subset of A_ell, W(B)>M, m>=3, tau_m=2^(m-1)+30<delta*x, set B_m=B intersect {s>k+54,P_s>tau_m}; k is the actual first cumulative-exponent crossing34. Put S10=1023/512. If

```math
L=M-\left[90+3\tau_m+56S_{10}\left(1+\left\lfloor\frac{u-1}{T}\right\rfloor\right)\right]>0,
\tag{FR04-SC6}
```

one height/cell and ordinal parity contain a matching of pairwise disjoint **closed** intervals [a,b], both endpoints in this same B_m, span<T, later weight>L/1120 and count>=1+floor(L/1120). Both endpoints have Gamma>=L_k+7*2^(m-3)-1, with Gamma=U_s-U_k+L_k-h_s-C_s^- and C_s^- the actual incoming54 surplus. Source deletion must precede reapplication of this lemma; an old matching cannot be assumed to survive deletion.

For the later specializations use the **exact adopted** retained set R_ell from FR04-C8/C9: dynamically captured original sources, s>=900, P_s>30, noncut, and the (R,G)=(53,31) face removed. Define H7=(h<=6 or incoming54 mixed) and H8=(h<=7 or incoming54 mixed). The two distinct adopted populations are

```math
\begin{aligned}
\mathcal D_\ell&=\{s\in\mathcal R_\ell:H_7(s),\ Q_s\ge3,\ s\ge80000,\ C_s^-\le2000000\},\\
\mathcal V_\ell&=\{s\in\mathcal R_\ell:H_8(s),\ Q_s\ge3,\ s\ge8000000,\ C_s^-\le300000\}.
\end{aligned}
\tag{FR04-SC7}
```

**Imported Bound Result.** On D_ell, ell32–44, W(D)>1753171 and one closed-interval-disjoint span<90000 matching has later weight>225081/2. On the different V_ell, ell27–44, W(V)>3269110 and such a matching has later weight>870510. These near matchings have no forced common height/cell or q orientation. Neither inclusion between D and V, nor addition of their weights, is licensed. Length26's captured H9 population is distinct; short1–25 is not universally captured.

<a id="fr04-r9"></a>

## FR04-R9 — reviewed original-source resonance compensation

**Bound Result.** **Status: Proved conditional in OAK04-RNC1; adopted with independent final assembly acceptance.**

Define a=53z-31u=414308493, d=12z-7u=2688674476 and b=24u-41z=2274365983. For 2<=R<=91 and arbitrary integer G,

```math
|Gu-Rz|\le d\iff(R,G)\in\{(12,7),(41,24),(53,31)\};\qquad
(R,G)\notin\{\cdots\}\Longrightarrow |Gu-Rz|\ge d+a.
\tag{FR04-R9.1}
```

**Proof of the arithmetic lemma.** If |Gu-Rz|<d+a, then
|53G-31R|< (53d+144a)/u<2. The integer 53G-31R is therefore -1,0 or1. Since 31*12=7*53+1, their solutions in 2<=R<=91 are exactly (12,7),(41,24),(53,31),(65,38). Their absolute residues are d,b,a,d+a, respectively. The fourth lies on the exterior boundary, proving both conclusions for all integer G.

For an actual interval I=[p,q), write

```math
\mathfrak d(I)=\sum_{t=p}^{q-1}(e_t-1)-\theta(q-p)=\log_2(w_q/w_p).
\tag{FR04-R9.2}
```

**Bound Result.** Let a0<b0<u be actual selected sources of equal height inside the same strict source cell. If their earlier actual packet P=[a0,v) has a nonexceptional aggregate in FR04-R9.1, its entire actual connector B=[v,b0) obeys

```math
v<b_0,\qquad \operatorname{sgn}\mathfrak d(B)=-\operatorname{sgn}\mathfrak d(P),\qquad
|\mathfrak d(B)|>\sigma:=414308492/137528045312.
\tag{FR04-R9.3}
```

**Proof.** The total endpoint defect has absolute value<d/u+lambda. The earlier packet has
|d(P)|-(d/u+lambda)>=a/u-(1+R/u)lambda>(a-1)/u, since R<=91<u and lambda<1/(4u). Exact addition d(P)+d(B)=d([a0,b0)) forces the opposite sign and strict margin. The connector cannot be empty. Its actual complete-reset partition contains at least one packet with the sign of its total. No claim about the omitted packet's selection, height or length follows.

**Bound Result: six source-preserving matching cases.** The original sources force the following disjoint same-height/cell matching, each edge satisfying FR04-R9.3:

| One actually selected length and original population | Exceptional source allowance | Strict later-weight lower | At least pairs | Span bound |
|---|---:|---:|---:|---:|
| 25, Q>=3 | 593775 | 2361233387/9748480 | 243 | <20000000 |
| 26, Q>=3 | 142506 | 7847198781/4874240 | 1610 | <4000000 |
| 27, Q>=3 | 27405 | 8348118333/4874240 | 1713 | <4000000 |
| 28, Q>=3 | 4060 | 8449715773/4874240 | 1734 | <4000000 |
| 29–31, Q>=3 | 0 | 8467384893/4874240 | 1738 | <4000000 |
| 32–44, full original A_ell | 0 | 3440044857/1218560 | 2824 | <4000000 |

**Proof of transport.** In the high-Q cases ell>=25 the only potentially exceptional aggregate is (53,31), requiring r=53-ell, Q=31-ell, E=84 and ell25–28. Every such source is dynamically captured because 84>=h+75. At fixed ell there are at most binom(30,31-ell) complete outgoing words, hence that many actual sources by absolute capture and least period, without multiplying by heads, heights or phases. Delete these from the SAME original high-Q population and reapply C6. The adopted predivision lowers are 7529450987/8704 at m19,T20million and 8467384893/4352 at m20,T4million. Subtract the indicated allowance, then divide by1120. The final full-original row has no exceptional aggregate since G>=ell>=32, and uses the adopted stronger predivision lower3440044857/1088 at m20,T4million. All counts are 1+floor(the displayed strict later-weight lower), using w_b<1. The first row retains Gamma>=L_k+458751; the others retain Gamma>=L_k+917503. Closed-interval disjointness supplies distinct compensating physical packets, one per pair.

**Scope.** The last row is not asserted high-Q. The six length cases are alternatives, not additive populations. Positive weight drift is not positive canonical-height gain. The small signed period total lambda does not bound unsigned connector variation; the coarse upper sum|e_t-log2(3)|<=z+theta*u<2z is nonclosing. No occupied matching upper is proved.

**Provenance:** OAK04/14 RNC.1–13; independent MAPLE04/13 and BIRCH04/37. Formal RNC-FC is not an integer-attained source theorem and is not a premise here.

<a id="fr04-r10"></a>

## FR04-R10 — corrected repeated-word source sieve and same-set complements

**Bound Result.** **Status: Proved conditional, consolidating reviewed ASH04-DPIN/SCAP/QREP, including the published successor correction.**

### FR04-R10.a. Exact fixed-source, identical-word criterion

Fix a complete reset-form word w=(1^r,2+d_1,...,2+d_ell), r,ell>=1, length R, exponent sum E, A=3^R, B=2^E, numerator C=C(w), and D_w=B-A. For a positive odd source Y and K>=1,

```math
Y\text{ realizes }w^K\text{ with final reset marker}\quad\iff\quad
2^{EK+2}\mid D_wY-C.
\tag{FR04-R10.1}
```

**Proof.** Put H_K=sum_{j=0}^{K-1}B^(K-1-j)A^j. Then H_K is odd, D_w H_K=B^K-A^K and the repeated numerator is C H_K. Since the word starts with exponent1 and R>=2, C=3^R mod4=-D_w mod4. The displayed modulus therefore forces Y=3 mod4, and
A^K Y+C H_K=B^K Y-H_K(D_wY-C)=3B^K mod4B^K. The imported exact word cylinder gives every positive odd intermediate state, exact exponent and final reset marker. Conversely the actual repetition satisfies H_K(D_wY-C)=B^K(Y-X_K); both ends are3 mod4, and H_K is odd, yielding the modulus.

**Bound Result.** For T=D_wY-C nonzero the maximum possible complete repetitions with the final reset marker is

```math
K_{\max}(Y,w)=\max\left(0,\left\lfloor\frac{\nu_2(|T|)-2}{E}\right\rfloor\right).
\tag{FR04-R10.2}
```

Keep T=0 separate: it is the fixed-point case of the exact word map, not a valuation to insert into FR04-R10.2. On a genuine least-period cycle with R<u this shorter actual return cannot occur. This does not assert absence of arbitrary shorter positive cycles outside the stated hypothesis.

For a genuine nonroot source of height h, discrete q<=u-1 and lambda<1/(4u) give
q/u+(1-v/u)lambda<1. Hence Y<2^(h+1)x<2^(h+76). With M=|D_w|2^(h+76)+C, an actual nonzero T satisfies 2^(EK+2)<=|T|<M. Thus

```math
K\le\left\lfloor\frac{\operatorname{bitlength}(M-1)-3}{E}\right\rfloor.
\tag{FR04-R10.3}
```

Indeed EK+2<=bitlength(M-1)-1. The old DPIN numerator -2 is safe but one-bit loose, not the exact rewrite; the published SCAP correction -3 is retained. The nonroot octave is not justified by discarding Lambda>1.

### FR04-R10.b. Original first-image injection gives a source-count bound

For one subset S of the original A_ell with Q_s>=q0, define S_K to contain precisely sources with v_s<u whose first image begins K actual complete (1,2) packets and the final reset marker, using the genuine cyclic lift when needed. If called an omitted prefix of a selected-to-selected connector, require this entire prefix to lie inside that actual connector. Set

```math
H_\ell(q_0)=9+\left\lceil3(47+\ell)/5\right\rceil-\ell-q_0,\qquad
d=H_\ell(q_0)+74-3K.
\tag{FR04-R10.4}
```

**Bound Result.** When H_ell(q0)>=2,

```math
\begin{cases}
\#S_K=0,\quad W(S_K)=0,&d\le0,\\
\#S_K\le2^d-1,\quad W(S_K)<2^d-1,&d\ge1.
\end{cases}
\tag{FR04-R10.5}
```

**Proof.** Different actual selected sources s<t have v_s<=t<v_t, since a complete reset packet contains no other reset. Their nonroot image phases and, by least period, image integers Y_s are distinct. The selected height equation and beta<3/5 give L_{v_s}<=H_ell(q0). Since x is an odd integer, x<=2^75-1, and therefore
0<Y_s+5<2^(H+76)-2^(H+1)+5<2^(H+76).
FR04-R10.1 for (1,2), whose D_w=-1 and C=5, says Y_s+5=m_s2^(3K+2), m_s>=1. Thus 1<=m_s<2^d; the m_s are injective in selected s. Count these integers and use each original w_s<1. In the empty case the weight is zero, never a claimed strict negative upper.

For q0=0, the strongest reviewed boundary table is:

| Original selected length | H upper | Last indicated repeat class | Source count / next forbidden class |
|---|---:|---:|---|
| 1–44 | 37 | K36 | <=7; K>=37 impossible |
| 26–44 | 27 | K33 | <=3; K>=34 impossible |
| 32–44 | 25 | K32 | <=7; K>=33 impossible |
| 44 | 20 | K31 | <=1; K>=32 impossible |

The corresponding positive-count source weights are strictly below7,3,7,1. These supersede the former loose repetition ceilings37/33/33/31 by36/33/32/31, respectively. At the literal root Y=x, not a nonroot image, FR04-R10.1 gives K<=24 directly; the root is not another selected source.

**Bound Result: high-Q same-population consequences.** On D_ell, ell32–44, q0=3 yields H<=22, so at most seven selected sources have K>=31 and none has K>=32. On V_ell, ell27–44, H<=24, so at most three have K>=32 and none has K>=33. Hence, on these separately defined original sets,

```math
W(\mathcal D_\ell\setminus(\mathcal D_\ell)_{31})>1753164\quad(32\le\ell\le44),\qquad
W(\mathcal V_\ell\setminus(\mathcal V_\ell)_{32})>3269107\quad(27\le\ell\le44).
\tag{FR04-R10.6}
```

For original high-Q length25, H25(3)=25 gives the separate K32 source cap7 and forbids K33, without requiring outgoing absolute capture at every length25 source. A terminal-root image cannot contribute to these long-repeat exceptions because its root repetition bound is24.

### FR04-R10.c. The actual later selected endpoint forces a further tail

Let s<t<u be consecutive in the one original A_ell, and suppose their actual connector starts at v_s with K complete (1,2) packets ending at b=v_s+2K<=t. The same attained integers satisfy

```math
Y+5=m2^{3K+2},\qquad Z:=X_b=4m9^K-5,\quad m\ge1.
\tag{FR04-R10.7}
```

For K>=27, 9^27>2^85 and Z>2^85, while the actual later selected X_t<2^(h_t+1)x<2^85. Therefore b<t. Its nonempty actual reset tail of duration g=t-b and exponent sum E_tail must satisfy

```math
2^{E_{\rm tail}}X_t=3^gZ+C(\text{tail})>3^gZ,\qquad
2^{E_{\rm tail}+h_t+1}x>3^g(4m9^K-5),
\tag{FR04-R10.8}
```

and E_tail>=bitlength(3^g(4m9^K-5))-85. This packages an inherited attained-word magnitude test for the specified prefix; it does not create a second clock budget or assert that a compensating tail exists for every aggregate.

**Scope.** Identical full words, final markers and one attained image integer are essential. No positive original mass is forced into the repeated subclass. The large heterogeneous complement remains uncontrolled. Later terminal-modified TVP, direct-join DJOIN and heterogeneous HC32 are not imported from their parent reviews.

**Provenance:** ASH04/30–32; ELM04/19 and WILLOW04/19 independently accept the exact source hierarchy and corrections.

<a id="fr04-r11"></a>

## FR04-R11 — two finite-local potential obstructions, with the real root seam

**Bound Result.** **Status: Proved on the explicitly declared finite-local class; supporting method lemma. The genuine-cycle context is not asserted for the local control.**

Use the saved actual P0112 root x=28086369906650861427707. Its after-head reset sources81,83,89 have actual height6; the two complete source intervals have words (1,2) and (1,1,2,1,2,3). The latter includes the omitted length-two packet86–89. Their literal incoming54 windows start after the first exponent-34 crossing k=24, but their clocks satisfy **7<P<8**, not P>30. Define I_ab=sum_{a<=t<b}widehat w_t.

**Bound Result.** A common height-affine potential Phi_t=c_{h_t}widehat w_t+d_{h_t}, with arbitrary real coefficients allowed to depend on this root and local length, cannot satisfy widehat w_a<=kappa I_ab+Phi_a-Phi_b on both intervals unless

```math
\kappa\ge282/589>\epsilon:=7781/5440000.
\tag{FR04-R11.1}
```

**Proof.** The two source weight multipliers are8/9 and1024/729; their source-normalized costs are5/3 and881/243. The identical endpoint heights cancel d6. Dividing by each earlier weight yields
1<=(5/3)kappa+c6/9 and 1<=(881/243)kappa-295c6/729.
Multipliers295 and81 cancel c6, giving376<=(2356/3)kappa. These are logical dual multipliers, not physical copies or selected weights.

**Bound Result.** Replace the potential by Psi_t=c_{h_t}x/X_t+d_{h_t}. On the same two finite-local intervals the required coefficient obeys

```math
\kappa\ge\frac{\mu_1+\mu_2}{(5/3)\mu_1+(881/243)\mu_2}>2/5>\epsilon,
\quad \mu_1=9Y_0(y-Y_2),\quad \mu_2=8Y_2(y-Y_0),
\tag{FR04-R11.2}
```

where Y0=X81, y=X83=(9Y0+5)/8>30 and Y2=X89=(729y+881)/1024.

**Proof.** Normalize the potential coefficients on the two intervals. They are (x/widehat w81)(y-Y0)/(Y0*y) and (9x/(8widehat w81))(Y2-y)/(y*Y2), so the indicated positive multipliers cancel them exactly. The affine equations give Y0-Y2=(1631y-13049)/9216>0 and 2Y0-y-Y2=(607y-18169)/9216>0. Thus mu1/mu2>9/4, and the numerator minus2/5 times the denominator equals mu1/3-547mu2/1215>0.

On a genuine closed cycle the normalized-weight potential has boundary Phi0-Phiu=-c0*delta, not zero; the inverse-state potential has Psi0=Psiu since X0=Xu=x and both heights are0. The height-six control does not bound c0, so FR04-R11.1 does not exclude all larger-kappa certificates with separately justified root credit. A full-period reward certificate must cover omitted packets too, with zero selected reward where appropriate.

**Scope.** The half-open test intervals are edge-disjoint but their closed intervals share83, so they are not an FR04-R7 matching. The symbolic root lift x+j2^140 preserves the finite exponent92 prefix of total139; nonzero lifts leave the numerical root band. Neither the local control nor its lift establishes full S129 licensing, original ARR membership, the P>30 carrier, or cyclic closure. No claim about arbitrary phase/word-dependent potentials follows.

**Compute Support.** The finite-local source predicates and literal words use the already saved [CPR1/14 witnesses](../../../cr14/2026-10-13-cr14-CPR1-14-files/witnesses.json), blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`, and the MAPLE04/10 certificate artifacts. No replay was performed for this assembly; independent source-semantic acceptance is ELM04/15, with WILLOW04/13 additionally accepting HAP1.

<a id="fr04-r12"></a>

## FR04-R12 — periodic zero-clock feasibility on one-orientation partial relations

**Bound Result.** **Status: Proved conditional in reviewed WILLOW04-SDRIFT-P/r2; supporting method lemma.**

Return to the genuine C1–C2 context. Set psi_t=x/X_t=widehat w_t/(1+P_t/x), so psi0=psiu=1. For nonroot a<b of equal height put xi=log2((x+P_b)/(x+P_a)), with0<xi<lambda. Then

```math
\log_2(\psi_b/\psi_a)=(q_a-q_b)/u+(b-a)\lambda/u-\xi.
\tag{FR04-R12.1}
```

Distinct integral fine residues and lambda<1/(4u) imply psi_b/psi_a>2^(3/(4u)) on q inversions and psi_b/psi_a<2^(-3/(4u)) on q rises. Also widehat w_a<Lambda*psi_a.

**Bound Result.** On **all equal-height q-inversion edges alone**, one potential Psi=-2u*psi satisfies

```math
\widehat w_a\le0\cdot I_{ab}+\Psi_a-\Psi_b,\qquad \Psi_0=\Psi_u.
\tag{FR04-R12.2}
```

On **all equal-height q-rise edges alone**, the different potential Psi=+4u*psi satisfies the same inequality and periodicity.

**Proof.** For inversions, Psi_a-Psi_b>2u*psi_a(2^(3/(4u))-1)>(3/2)ln2*psi_a>Lambda*psi_a. Here ln2>2(1/3+1/81)=56/81, so(3/2)ln2>28/27>1+2^-40>Lambda. For rises, write t=3ln2/(4u) in(0,1); 1-exp(-t)>t/2 gives4u*psi_a(1-exp(-t))>(3/2)ln2*psi_a. This proves both separately.

**Scope.** These are two different sign choices, not one potential on mixed orientations. Partial inversion pairs do not tile the root-to-root period or cover every original selected reward. Their edge feasibility with kappa0 does not make physical connectors free. The adopted H7/H8 near matchings have different, unrestricted pair orientations. Thus this does not contradict R3's mixed-sign finite-local obstruction or supply an occupied-weight upper. The old nonperiodic SDRIFT mechanism is superseded on this seam-safe observation class, not on unrelated pair families.

<a id="fr04-r13"></a>

## FR04-R13 — falsification of an unconditional local packet-internal terminal-Q tax

**Bound Result.** **Status: Falsified assertion, with a proved local counterfamily in reviewed ELM04-TE1; supporting method lemma.**

This statement substitutes the finite-positive-integer local packet class for C1's genuine-cycle assumption. For a complete word g=(1^r,2^(ell-1),2+Q), all prefix sums before its last edge are independent of Q. Consequently

```math
\begin{gathered}
W([s,v))=w_sK_{\min}(r,\ell),\qquad
K_{\min}=\sum_{j=0}^{r-1}(2/3)^j+(2/3)^r\sum_{j=0}^{\ell-1}(4/3)^j,\\
w_v/w_s=2^{r+2\ell+Q}/3^{r+\ell}.
\end{gathered}
\tag{FR04-R13.1}
```

The actual local P0112 packet100–106 is (1,1,1,1,1,7), with r5,ell1,Q5, predecessor exponent3 and following exponent1. Its internal factor is665/243=K_min(5,1), while its image factor is4096/729. The full eight-edge word from99 is (3,1,1,1,1,1,7,1), total exponent16. Adding2^18*j, j>=0, to its initial positive odd integer adds3^k*2^(18-p_k)*j at stage k. The shift before each valuation has at least the required two spare dyadic bits, preserving exact exponents, positive odd states and both reset markers.

Therefore every c>0 fails the assertion that **every** such locally attained packet satisfies

```math
W([s,v))\ge w_s\bigl(K_{\min}(r,\ell)+cQ\bigr).
\tag{FR04-R13.2-false}
```

The final edge changes the image and next-packet weights rather than an already-owned internal pre-edge term. This does not refute a correctly conditioned image-plus-connector cost, or establish the counterfamily's original ARR selection, licensed head or cycle seam. The lifted packets need not share one numerical global root.

**Compute Support.** The unchanged finite seed and markers are in the CPR1/14 witness identified in FR04-R11. The local algebra and lift are independently accepted in WILLOW04/14 and FIR04/23; the assembly did not re-execute the witness code or promote a new empirical census.

<a id="fr04-r14"></a>

## FR04-R14 — strongest-prior absorption of the separate image scalar price

**Bound Result.** **Status: Proved conditional in reviewed FIR04-IMG-ABS; supporting comparison and pruning lemma.**

Take a genuine proper connector [v,b) from a true reset image Y=X_v to a later reset. Write g=b-v, r=nu2(Y+1)-1>=1 and rho=2/3. The first r edges are exponent1 and a positive edge must follow before another reset, hence g>=r+1.

**Bound Result.** The adopted geometric floor B_g and the image-readable first-run floor C_r on the SAME normalized clock satisfy

```math
\begin{gathered}
W([v,b))\ge B_g:=3w_v(1-\rho^g),\qquad C_r:=3w_v(1-\rho^{r+1}),\\
B_g-C_r=3w_v(\rho^{r+1}-\rho^g)\ge0,
\quad B_g=C_r\iff g=r+1.
\end{gathered}
\tag{FR04-R14.1}
```

For g>r+1, the first positive exponent e=e_{v+r}>=2 is nonterminal, and

```math
W([v,b))\ge B_g+(2^e-2)w_{v+r}(1-\rho^{g-r-1})>B_g>C_r.
\tag{FR04-R14.2}
```

**Proof.** Minimal exponent1 continuation has geometric weights w_v*rho^j, proving B_g. The first r+1 actual pre-edge terms give C_r. Their difference and equality case follow from0<rho<1. When the positive exponent is nonterminal, each subsequent term is at least2^(e-1) times the corresponding all-one term. Summing the geometric tail difference yields exactly the correction in FR04-R14.2. At g=r+1 that positive edge is terminal, changes no pre-edge term in the interval, and its magnitude creates no internal uplift.

**Absorption scope.** A candidate graph already retaining the actual duration and B_g gains no additional scalar rejection by imposing C_r. It must not add B_g and C_r as separate debits. The source integer, forced run, nonterminal prefix and attained endpoint remain useful predicates; a graph without those hypotheses is not claimed covered. At a touching boundary v=b the gap is empty and the image charge is zero. At a terminal root image v=u, w_u is not charged. Summation requires a common actual clock, disjoint owned edges and the true root prefix/suffix. This is not a new conservation law or a capacity upper.

## Open boundary and imported capacity interface

The imported sufficient targets remain **upper bounds still to be proved**: an original-target-covering actually attained relation with maximum later-endpoint canonical matching weight <=225081/2 for the H7/S47 ell32–44 carrier, or <=870510 for the separate H8/CB10 ell27–44 carrier. The maximum is over compatible, closed-interval-disjoint actual pairs with one common root/head and the original source predicates. A source-word congruence, small repeated-word exception, formal countercontrol or uniform local potential test does not establish this maximum.

No selected length is excluded. Short1–24 retains its all-length forks; length25 has its own high-Q/CELLPAIR population without universal capture; length26 keeps a separate captured H9 population; H7 on27–31 and H8 on27–44 retain their different guards. Literal histories and actual heterogeneous intermediate words must remain on the same witness.

## Exact source and independent-review map

All filenames below are relative to the FR04 round directory; every label above refers to these unchanged primary bytes. A source review is not acceptance of this assembled file.

| Draft mechanism | Primary source / exact Git blob | Independent receipt / exact Git blob |
|---|---|---|
| FR04-R9 | `2026-10-13-fr04-OAK04-14-work.md` / `4def27cb0fc41ff2bbcc6b523692c869dffd0cc8` | `2026-10-13-fr04-MAPLE04-13-rev.md` / `5ac3ec6da2cc8109159b5a28925b9298d897697e`; also `2026-10-13-fr04-BIRCH04-37-rev.md` / `e50b0cbb7a6a7cde6e7298f0745d9ac30e547d43` |
| FR04-R10 exact word | `2026-10-13-fr04-ASH04-30-work.md` / `32330d4c7edde0c03fc3e0ac358e320bf3390bb2` | `2026-10-13-fr04-ELM04-19-rev.md` / `f2c62fa5421545618143d5df23e4b2cfe31f518c` |
| FR04-R10 corrected cap and tail | `2026-10-13-fr04-ASH04-31-work.md` / `84e026517ae3d21fdd5af0754c33ab16fdd670b1`; `2026-10-13-fr04-ASH04-32-work.md` / `22a29d633342c60a21099eb5d89ee2bb6ca6b7cb` | `2026-10-13-fr04-WILLOW04-19-rev.md` / `35392ebc2c6713687df5479cfadc9713db56a4da` |
| FR04-R11 | `2026-10-13-fr04-MAPLE04-10-files/height-affine-certificate.md` / `dff3e34e1b017b082a795f22d4eebf9c49d68984`; `2026-10-13-fr04-MAPLE04-10-files/reset-balance-and-periodic-potential.md` / `c8b0f12d295dd07cd4f84dfb72d8b1f81e2b8a54` | `2026-10-13-fr04-ELM04-15-rev.md` / `8a021d273fc159540e24d05df49db5b7e2613a7d`; HAP1 also `2026-10-13-fr04-WILLOW04-13-rev.md` / `98ff1310954d95f15cdff2c9f5e8ab6d8c96eee3` |
| FR04-R12 | `2026-10-13-fr04-WILLOW04-16-work.md` / `83790a78837753893e49b977d9182d88795c49d0` | `2026-10-13-fr04-ELM04-21-rev.md` / `d76415b7492739beac099508b4429b60880b00d1` |
| FR04-R13 | `2026-10-13-fr04-ELM04-14-work.md` / `eb47b6b781fe98c9032d94efee441bd0a8fd3fd2` | `2026-10-13-fr04-WILLOW04-14-rev.md` / `5c975a237064fbde7e5275de0ab2f6ae8b687196`; `2026-10-13-fr04-FIR04-23-rev.md` / `02433a81c6d4c889909b9cf2b86bd3a34d1a68b6` |
| FR04-R14 | `2026-10-13-fr04-FIR04-24-work.md` / `f12b4a9df1a76320c279d34859e31214d7d05c17` | `2026-10-13-fr04-MAPLE04-13-rev.md` / `5ac3ec6da2cc8109159b5a28925b9298d897697e` |


Final assembled-source acceptance: [ASPEN04/20](../../2026-10-14-fr04-ASPEN04-20-rev.md). No optional held extension is a premise.

## Open boundary

No uniform occupied-return upper or selected-length/full-row exclusion is proved. Short lengths remain live. H7/H8 and five cell/height populations are nonadditive. Isolated FJ/ROOTGATE runs remain supporting source evidence.

## Source map

[MAPLE04/09 source](../../2026-10-12-fr04-MAPLE04-09-prop.md), [independent final assembly review](../../2026-10-12-fr04-MAPLE04-09-files/reviews/assembly-review.md). Prior source/review register remains Section12 of that frozen assembly.
