# WOLF2 — corridor packing, entrance costs and root elimination

Owner: `cr04/WOLF2/01`; [primary](../../2026-09-25-cr04-WOLF2-01-work.md).  
Source cutoff: 2026-09-25, after publication of the bounded audit and before return.  
Status: author analytic proofs and exact supporting checks; independent review pending.  
Scope: nontrivial positive core zeros and explicitly identified relaxations. No all-cycle exclusion, unchanged-R1 rejection or full R1 survivor is inferred from a global-screen calibration.

## 1. Sources and conventions

Use [DX-C.1, DX-C.2, DX-R1/R3/R17/R18](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), blob `0b6655c828c743d249e37d68ea21bd07f81dd68f`, at research baseline `5ad19827261a4c3af4381b5a38bdeba7501eaaa5`. In particular,

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad \alpha=n/u,\quad m_t=\lfloor t\alpha\rfloor,
\quad a_t=m_{t+1}-m_t-1.
```

A legal bridge has $L_0=L_u=0$, $L_t\ge0$, $L_{t+1}\le L_t+a_t$, and odd gaps $g_t=a_t+L_t-L_{t+1}$. All times may be lifted periodically. A core zero has distinct positive integral odd states

```math
X_{t+1}=\frac{3X_t+1}{2^{1+g_t}},
\qquad X_t<2^{L_t+1}m_{\mathrm{mech}}.
\tag{1}
```

The distinctness and ceiling are imported, not assumptions about an arbitrary R1 mixture. Equal physical parity factors of length $b$ at integer starts force their difference to be divisible by $2^b$ (DX-R3). Our intervals always have $d<u$ edges, so their $d+1$ odd states are distinct on a core zero.

R1 means the exact [RABT1/03 Entry 1](../../../cr03/2026-09-24-cr03-RABT1-03-work.md), source blob `414c4dbf738dc0a59852ddca13b0f50b03c6eaaf`. Its original candidate roots, anchors, one-generation restrictions, joint supported legal distribution and remaining mean-source gates are retained. Supporting profiles individually having root $x$, hidden integer trajectories, and full factor injectivity are explicitly omitted there.

The $q+1$ complexity primitive is standard mechanical/Christoffel-word combinatorics, not an external novelty claim. A direct proof is included below. External comparison: Carey–Clampitt, *Partitioned Factors in Christoffel and Sturmian Words*, arXiv:1804.08724, abstract (circular length-$q$ factors). Repository-relative novelty remains restricted to the local aggregation and root/coverage consequences; indexed search was not reliable enough to certify absence of every analogue.

## 2. W1 — simultaneous low-height flat-window packing

For $1\le q<u$ and $h\ge0$, define

```math
F_{h,q}(L)=\{t\bmod u:L_t=L_{t+1}=\cdots=L_{t+q}\le h\}.
```

**W1.** For a core zero,

```math
2^{\lfloor q\alpha\rfloor}\ge2^{h+1}m_{\mathrm{mech}}
\quad\Longrightarrow\quad |F_{h,q}(L)|\le q+1.
\tag{W1}
```

**Proof.** Put $\beta=z/u$. A length-$q$ mechanical increment factor is determined by the $q$ numbers $\lfloor\theta+i\beta\rfloor$, $1\le i\le q$, with $\theta\in[0,1)$. Their at most $q$ internal discontinuities divide that interval into at most $q+1$ factor classes. At a flat start, the actual gap factor equals this mechanical factor. Its physical word has length

```math
q+\sum_{i=0}^{q-1}a_{t+i}=m_{t+q}-m_t\ge\lfloor q\alpha\rfloor.
```

If there were more than $q+1$ flat starts, two would have the same increment factor, hence the same physical parity prefix of length $\lfloor q\alpha\rfloor$. Their distinct positive integral states are both below the displayed ceiling, contradicting divisibility of their difference by that modulus. The two starts need not have the same plateau height. QED.

For a nonconstant bridge, let maximal cyclic constant-height runs have lengths $b_j$ and heights $h_j$. Exactly $(b_j-q)_+$ starts in that run remain flat for $q$ edges. Therefore W1 is equivalently

```math
\sum_{j:h_j\le h}(b_j-q)_+\le q+1.
\tag{W1-PACK}
```

Do not use this run formula for the constant cyclic word: the mechanical branch has $u$ flat starts, and W1 directly gives $u\le q+1$ when its threshold applies.

## 3. W2 — every descending corridor has bounded length

Let $[p,r]$ be nonincreasing, $d=r-p<u$, $h=L_p$, $l=L_r$, and let $s$ be its number of strict falls. There are $s+1$ constant blocks among its $d+1$ vertices.

**W2.** Under W1's threshold at height $h$,

```math
d\le(s+2)q\le(h-l+2)q.
\tag{W2}
```

**Proof.** If those block lengths are $b_1,\ldots,b_{s+1}$, their internal flat windows are distinct starts in $F_{h,q}$. Consequently

```math
d+1=\sum b_j\le(s+1)q+\sum(b_j-q)_+\le(s+2)q+1.
```

Every strict integral fall spends at least one of the $h-l$ descending height units. QED.

For consecutive original all-rise anchors, exclude the individually recorded rising edge and apply W2 to each remaining nonincreasing corridor. Its endpoints, heights and length are already in the original record. This gives an **all-root selected-record exclusion** whenever one corridor violates W2. No hidden fall placement, histogram allocation or special source face can rescue that record. This rejects genuine zeros in that class; it is not an assertion that the unchanged R1 relation is empty.

Define, when it is less than $u$,

```math
q_h=\min\{q\ge1:2^{\lfloor q\alpha\rfloor}\ge2^{h+1}m_{\mathrm{mech}}\}.
```

Then $d\le(h-l+2)q_h$. DX-R18.7 imports the uniform mechanical-root bound $m_{\mathrm{mech}}<(1000/3)n^{14.3}$. Thus $q_h=O(h+\log n)$, uniformly in the core domain once the displayed threshold is available. Bounded-height zeros have every such gap $O_H(\log n)$; height $O(\log n)$ gives $O((\log n)^2)$ gaps. This controls **maximum gap**, not merely the average gap supplied by global rise/change counts. Large-height or sufficiently short gaps remain.

## 4. W3 — the entrance integer pays an exponential corridor cost

This result needs only a positive, pairwise-distinct integer odd trajectory on the interval with $g_t\ge a_t$; it does not require a closed cycle. A core zero supplies these hypotheses automatically on every descending interval of length less than $u$.

For a phase $p$ and entrance $X>0$, define the flat-mechanical envelope

```math
Z_0(X)=X,\qquad
Z_{j+1}(X)=\frac{3Z_j(X)+1}{2^{1+a_{p+j}}},
\qquad U_{p,d}(X)=\max_{0\le j\le d}Z_j(X).
\tag{W3-E}
```

Every actual nonincreasing path satisfies $X_{p+j}\le Z_j(X_p)$ by monotonicity, since $g_{p+j}\ge a_{p+j}$. Write $Z_j(X)=A_{p,j}X+B_{p,j}$; these are explicit positive-slope rational affine functions computed by the displayed recurrence.

There is also a phase-independent upper bound:

```math
U_{p,d}(X)<2X+\frac{2d}{3}.
\tag{W3-U}
```

**Proof of W3-U.** Let $\eta=3/2^\alpha<1$. A product of $k$ flat mechanical multipliers is

```math
\frac{3^k}{2^{m_{v+k}-m_v}}<2\eta^k<2.
```

Expanding the affine recurrence for $j\ge1$ gives one initial-state product and $j$ suffix products divided by three. Thus $Z_j(X)<2X+2j/3$. The $j=0$ case also satisfies the stated bound. QED.

**W3 (collision cost).** If the actual interval has $s$ strict falls and

```math
1\le q<u,\qquad d>(s+2)q,\qquad M_q=2^{\lfloor q\alpha\rfloor},
```

then

```math
U_{p,d}(X_p)>M_q,
\qquad
X_p>\frac{M_q}{2}-\frac d3.
\tag{W3}
```

**Proof.** The interval has more than $q+1$ flat starts by the packing algebra in W2. Two have equal mechanical factors. If $U_{p,d}(X_p)\le M_q$, their two distinct positive integral states differ by a positive multiple of $M_q$ while their absolute difference is smaller than $M_q$, impossible. Combine with W3-U. QED.

The exact envelope also gives the sharper explicit rational threshold

```math
\tau_{p,d,q}
=\min_{0\le j\le d}\frac{M_q-B_{p,j}}{A_{p,j}},
\qquad
X_p>\tau_{p,d,q}.
\tag{W3-SHARP}
```

Indeed $\max_j(A_{p,j}X+B_{p,j})>M_q$ is equivalent to $X$ exceeding at least one of the displayed thresholds. This is a scalar calculation, not a new support-hull solver. The simpler threshold $M_q/2-d/3$ is sufficient when a compact certificate is preferable.

For a record whose corridor drops $\Delta=h-l$, take

```math
q=\left\lfloor\frac{d-1}{\Delta+2}\right\rfloor.
\tag{W3-RECORD}
```

When $q\ge1$, it satisfies $d>(\Delta+2)q\ge(s+2)q$ for every permitted hidden fall allocation. Thus W3 becomes a **record/entrance-tuple inequality valid on every genuine zero selecting the record**, not a test of only one convenient completion. In particular, a long initial flat segment from the canonical root forces that root itself above the displayed threshold.

## 5. W4 — eliminate the anchor into one canonical-root floor

For each relevant original-anchor corridor $(p,r)$, let $q$ be W3-RECORD. For $q\ge1$, set

```math
T_{p,r}=\frac12\,2^{\lfloor q\alpha\rfloor}-\frac{r-p}{3},
\qquad
\kappa_{p,r}=\min\{k\in\mathbb Z_{>0}:k\text{ odd},\ 3\nmid k,\ k>T_{p,r}\}.
\tag{W4-K}
```

For $q=0$, impose no additional condition. W3 proves $x_p\ge\kappa_{p,r}$ on genuine zeros. The sharp threshold from W3-SHARP may be used in a separately specified strengthened cut; **the C0 revision below uses only W4-K**, matching the audited compact inequality.

Use the actual mean source from R1, $v=\operatorname{Green}(y)$, with $v_0=x$ and

```math
2^{1+a_i}v_{i+1}-3v_i=y_i,\qquad 0<y_i\le1.
```

For the canonical representative $0\le p<u$ define

```math
A_p=\frac{3^p}{2^{m_p}},\qquad
B_p=\frac{\sum_{i=0}^{p-1}2^{m_i}3^{p-1-i}}{2^{m_p}},
\qquad A_0=1,\ B_0=0.
```

The same-source recurrence gives, for every R1 witness,

```math
x_p=2^{h_p}v_p\le2^{h_p}(A_px+B_p).
\tag{W4-CAP}
```

Consequently define the record-only floor

```math
K(\theta)=\max_{(p,r):q\ge1}
\frac{2^{-h_p}\kappa_{p,r}-B_p}{A_p},
\tag{W4-ROOT}
```

using zero when there are no additional corridors. Every genuine zero selecting $\theta$ has $x\ge K(\theta)$. Every C0-admitted root below is also at least $K(\theta)$.

**Quantifiers.** For each fixed record, **all** its candidate roots $x<K(\theta)$ are rejected by C0, independently of which allowed anchored tuple they might supply and independently of which common legal source witnesses that tuple. If $\sup J_\theta<K(\theta)$, the entire C0 relation is empty on the record. Equality at the floor is not automatically rejected. Candidate-root pins remain those of the original $J_\theta$; no independent CRT coordinate choices have been introduced.

This is a composition of a new local use of factor injectivity with the existing positive Green recurrence. The Green envelope itself is not claimed as novel.

## 6. Exact revision receipt — WOLF-C0

This is an owned, deliberately declared zero-sound revision, **not** a retroactive change to CR03-R1 or a round-global R2.

```math
\mathscr R^{\mathrm{WOLF-C0}}(\theta,x)
=\{y\in\mathscr R^{\mathrm{CR03-R1}}(\theta,x):
\mathcal X_A(y)_p\ge\kappa_{p,r}
\text{ for every original nonincreasing anchor corridor with }q\ge1\}.
\tag{C0}
```

1. **Domain/carrier/strata:** all R1 core rows and records, all terminal gaps; mechanical singleton remains a separate branch. Only genuine nonincreasing original-anchor intervals of length $d<u$ receive the cut. Recorded rising edges receive none.
2. **Observation/information policy:** exactly the original all-rise/mechanical observations and anchors. No hidden parity bits or new measured states; $d,h_p,h_r,p$ are original-record fields. The new inequality is a mathematical consequence of omitted hidden integer-factor compatibility.
3. **Roots/window/pins:** original $J_\theta$, root and terminal pins unchanged; W4 is a derived necessary floor, not a redefinition of the old window.
4. **Common witness and soundness:** one and the same R1 source distribution, projected mean $y$, anchor tuple and old mean-source gates. R1-C6 sends each genuine core zero to its point mass; W3 supplies all added inequalities on that tuple. Therefore every genuine core zero still enters C0, and C0 is a subset of R1.
5. **Inherited ledger:** every R1 clause is imposed unchanged. W4-K is additionally imposed. Full hidden integer trajectories, complete factor injectivity, adaptive propagation, per-support root equality and exact discrete attainment remain omitted; W1-PACK is not additionally imposed on every C0 support profile. The original tuple still conditions its own support system.
6. **Objective/charging:** root/tuple admission and whole-record rejection. No independent response budget, duplicate charging, or extra local distribution is introduced. At a supplied tuple, the underlying LF membership problem is unchanged after the new finite cuts pass.
7. **Relaxation/nonvacuity/coverage:** C0 is only a necessary model, not exact cycle realization. The fixed calibration below proves nonimplication by named per-profile global screens, not strictness against full R1. No complete C0/R1 survivor is supplied. Trivial positive-cycle preservation and noncoprime transfer are outside the core exclusion claim, not silently settled.
8. **Baseline/prior comparison:** R1 and DX pins in section 1; W1--W4 here. W1/W2 are localized corollaries of factor separation; W3/W4 connect those corollaries to the actual integer entrance/canonical root. LF and BL are not reconstructed or superseded.

## 7. Exact finite separation and whole-record coverage

The [executed checker](../code/corridor_audit.py), [complete output](../data/corridor-audit.json), and [run receipt](../run.md) supply one reproducible profile on $(n,u)=(2024,1277)$:

```math
H=g=1,\quad(c_0,c_1)=(640,637),\quad R=148,\quad\chi=296,
\quad\lfloor m_{\mathrm{mech}}\rfloor=153504,
\quad b=19,\quad\ell_H=20,
\quad(N_0,N_1)=(953,2024).
```

There are 147 early singleton high plateaus and one high plateau on indices $650,\ldots,1139$. Exact arithmetic verifies G1, G17, G18 and G25 at root class $91\pmod{108}$. The latter check uses the table's zero floor and **does not assert that any number in that class belongs to the original root window**. Neither the remaining old mean-source predicates nor a full R1 integer tuple is checked.

At height one, $q_1=13$. This profile has 886 flat starts, violating W1's capacity 14. Its 489-edge constant-height interval violates W2's bound 26.

There is a stronger **analytic whole-record** consequence. Its last recorded rise is $649\to650$; the original terminal anchor is $1276$ at height zero. Every profile with this same complete-rise record is nonincreasing on $[650,1276]$, with $d=626$ and height drop one. W2 requires

```math
626\le(1-0+2)\,13=39,
```

which is impossible. Thus **no genuine core zero selects that entire record**, for any root or hidden fall allocation, although the named per-profile global screens have a legal passing allocation. This is a separator against those explicitly checked screens; no strict full-R1 admission witness is claimed.

The broader author proof applies to every record containing a corridor violating W2, not only this finite row. The finite example merely shows that the added local information is not supplied by G1/G17/G18/G25 alone.

## 8. Independent-peer audit and residual middle sector

Read [RABT2/01](../../2026-09-25-cr04-RABT2-01-work.md), blob `8a01b510550ddb075f23cc515e07ab69ee0f9623`. **Accept C1 under its explicit displayed odd-unit port hypotheses**, independently of its proposed R1 transfer: $c\sigma=2cdY-9X-3$ is even; $c=2$ forces integral $\sigma$; $c=4,\sigma=3/2$ gives $2cdY=9(X+1)$, contradicting $3\nmid Y$. At the two endpoint values, the middle gauge has denominator dividing both a power of two and three, hence is integral; its parity/rescaling and unit property follow as stated. This acceptance covers only C1, not the uncompleted provenance of those ports from every old R1 clause.

**RABT2 request disposition: accepted as complementary coverage analysis.** If its proposed height-one transfer is established, nonrealizing R1 mixtures require a nonconstant original-anchor corridor of at least five edges. A hypothetical genuine height-one zero, independently, satisfies W2's upper bound $d\le3q_1$ on each descending unit-drop corridor. Therefore the two routes leave a real middle-length sector, schematically $5\le d\le3q_1$, rather than closing the problem. Constant-height corridors are already deterministic by the record, and multi-level corridors remain another residual sector. On the old SG4 short-corridor construction, W3's compact lower bounds can be vacuous; this work does not solve TIGR2's root-driven BL target.

**To a coverage/review agent:** audit the collision modulus, cross-height packing, closed-interval count and the W3-to-W4 root quantifiers. **To RABT2/TIGR2:** use the maximum-gap ceiling to state the remaining short/middle-corridor obligation precisely; do not infer that every surviving short corridor determinizes. **To ORCA2:** the mechanical singleton is separated above; no mechanical exclusion is counted as an independent WOLF2 result.

## 9. Disposition and integration debt

Established by author proofs: W1 packing, W2 arbitrary-height corridor bounds, W3 entrance-state cost and exact phase envelope, W4 root elimination, and C0 core-zero soundness. The fixed certificate separates these local constraints from G1/G17/G18/G25 at the stated restricted scope. Supporting code completed its original bounded domain with zero discrepancies; that is not independent mathematical review.

Repository comparison: W1/W2 are corollaries/localized applications of DX-R3 and the mechanical factor count, not new parity facts; W3/W4 provide an entrance/root interface absent from the named global count formulas; further repository overlap is not certified away. These are orthogonal to TIGR1 F1/F1B/F2's specifically coded rise-policy rejection, not a universal replacement for it.

Proposed standing home **after independent review and overlap resolution**: DX physical-factor results for W1--W3 and their proofs; a cross-reference from RR/GC admission to the root-cut composition. Keep C0 as an owned comparator unless the team adopts it explicitly. Preserve R1/BL/LF scope; do not canonically promote a claim of a full R1 survivor, strictness against full R1, exact realization, or all-cycle exclusion.
