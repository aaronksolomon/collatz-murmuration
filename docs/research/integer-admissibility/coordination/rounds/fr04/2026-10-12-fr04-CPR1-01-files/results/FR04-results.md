# FR04 — actual selected-source returns and conditional capacity interfaces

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


## Open boundary

No uniform occupied-return upper or selected-length/full-row exclusion is proved. Short lengths remain live. H7/H8 and five cell/height populations are nonadditive. Isolated FJ/ROOTGATE runs remain supporting source evidence.

## Source map

[MAPLE04/09 source](../../2026-10-12-fr04-MAPLE04-09-prop.md), [independent final assembly review](../../2026-10-12-fr04-MAPLE04-09-files/reviews/assembly-review.md). Prior source/review register remains Section12 of that frozen assembly.
