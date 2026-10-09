# FR02 — selected integer compatibility on the frontier row

Date: 2026-10-08 (America/Los_Angeles). Status: FR02-local reviewed mathematical results, revision 2. Mathematical source baseline: main 92d6aa309a6ea1ebbb6db543f4b38cfa96425fda; repair baseline: main 4f788609.
This file follows the [research results standard](../../../../../../results-file-standard.md). Its FR02-R labels are **local** to this round, not general-row canonical results or global theory-index entries.
[Repair and adoption receipt](../../2026-10-08-fr02-CPR1-01-int.md); [revision 1 and original consolidation](../../2026-10-08-fr02-FINT1-01-int.md); [FR01 results precedent](../../../fr01/2026-10-03-fr01-FPLAN1-05-files/results/FR01-results.md).

This revision supersedes [FINT1's revision 1](../../2026-10-08-fr02-FINT1-01-files/results/FR02-results.md) for imports of the same four local result families. The original result labels and theorem conclusions are retained.

The genuine frontier row is **not excluded**. Only the accepted R1/R5/R6/R10 families are integrated here; R2–R4/R7–R9 remain held in the original consolidation receipt. Every theorem applies to a hypothetical *genuine positive integer* cycle with its explicitly stated hypotheses. Relaxed rational, local-ancestry or model configurations are not claimed as cycles.

## Common Result Context

Fix one coprime frontier row and one hypothetical least-period genuine positive odd-state cycle with canonical (not necessarily minimal) root $x=X_0$:

```math
(n,u,z)=(217976794617,137528045312,80448749305),\quad
n=u+z,\quad \gcd(u,z)=1,\quad
D=2^n-3^u>0,\quad
\Lambda=2^n/3^u=1+\delta,
\tag{FR02-C1}
```

```math
0<\delta<2^{-40},\quad u\log_2\Lambda<\frac14,\quad
u<2^{38},\quad 2^{71}\le\min X_t,\quad
2^{71}+3\le x<2^{75}.
\tag{FR02-C2}
```

For the genuine legal bridge and its actual successors, set

```math
U_t=\lfloor tz/u\rfloor,\quad m_t=\lfloor tn/u\rfloor=t+U_t,\quad
q_t=[tz]_u,\quad B_t=m_t-L_t,\quad
e_t=B_{t+1}-B_t=1+g_t\ge1,
\tag{FR02-C3}
```

```math
L_0=L_u=0,\quad L_t\ge0,\quad
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=X_0,\quad
Dx=\rho(L)=\sum_{t=0}^{u-1}3^{u-1-t}2^{B_t}.
\tag{FR02-C4}
```

No determinant-primality, minimum-root or binary positive-exponent restriction is added. All licensed root intervals, sixteen surviving S129 heads and legal tails remain. FR01.C1–C3 is **imported proved** notation; its weaker partial FR01.C4–C6 carrier does **not** imply FR02-C4. Exact successors and closure are genuine-target premises here.

Define the canonical normalized phase weights

```math
A_t=3^t2^{-B_t},\quad
w_t=\frac1{\Lambda A_t}
=2^{-L_t-q_t/u}\Lambda^{t/u-1},\quad
W(S)=\sum_{t\in S}w_t,\quad W=W(\{0,\ldots,u-1\}).
\tag{FR02-C5}
```

**Imported proved fixed-row data.** The reviewed OAC/RR/CRF/CEDAR basin, product and seam bounds give

```math
B_*=\frac{21218888209}{10},\quad
\delta x>B_*,\quad
\mu=W-C,\quad C=\frac3{\Lambda}+\frac3{d-3}<6,\quad
\mu>\frac{630000000000}{101}-6,
\quad d=2^{G_{\rm seam}+1},\quad G_{\rm seam}=g_{u-1}=1+L_{u-1}\ge1.
\tag{FR02-C6}
```

Here $G_{\rm seam}$ is the actual incoming canonical seam gap, not a reset-block gap sum or an unspecified S129 head position. The various phase masses below normalize the same closure correction; they are not independent costs.

## FR02-R1 — monotone closure clock and forced reset population

**Status: Proved** on FR02-C1–C6. Define $\theta_t=X_t/(A_tx)-1$ and $\pi_t=w_t/W$. Then

```math
\theta_0=0,\quad\theta_u=\delta,\quad
\theta_{t+1}-\theta_t=\frac1{3A_tx}>0,\quad
W=\frac{3\delta x}{\Lambda},\quad
\frac{\theta_{t+1}-\theta_t}{\delta}=\pi_t.
\tag{FR02-R1.1}
```

Let $\mathcal V=\{v\in\{1,\ldots,u-1\}:g_{v-1}\ge1,\ g_v=0\}$ be nonroot actual reset valleys, $V=W(\mathcal V)$ and $m_H=\#\{v\in\mathcal V:L_v\le H\}$.

**Bound Result.** For $K=u/2-1=68764022655$ and $V_*=B_*/[2(1+2^{-40})]-1$,

```math
V>V_*,\quad
m_H>\frac{2^{H+1}V_*-K}{2^{H+1}-1},\quad
m_7\ge795442142,\quad m_9\ge994763493.
\tag{FR02-R1.2}
```

Thus one $(L_v,U_{v+1}-U_v)\in\{0,\ldots,9\}\times\{0,1\}$
signature occurs on at least $49738175$ genuine pairwise state-disjoint
reset successor pairs. This identifies *a* signature, not its location.

For the one genuine logarithmic closure measure,

```math
\Omega_t=\frac{\log(1+1/(3X_t))}{\log\Lambda},\quad
\sum_{t<u}\Omega_t=1.
\tag{FR02-R1.3}
```

**Bound Result.** The same class of low reset valleys carries

```math
\Omega(\mathcal V\cap\{L_v\le9\})>\frac3{20}.
\tag{FR02-R1.4}
```

**Proof.** From $A_{t+1}=3A_t/2^{e_t}$ and the exact successor equation,
$\theta_{t+1}-\theta_t=1/(3A_tx)$. Telescoping and $A_u=1/\Lambda$ prove R1.1.
On zero gaps $w_{t+1}=2w_t/3$; on positive gaps
$3(w_{t+1}-w_t)=w_t+(2^{e_t}-4)w_t$.
Summing zero runs followed by complete positive blocks telescopes to

```math
W=6V+3(1+\Lambda^{-1})-6P-E,\qquad
P\ge0,\quad E=\sum_{g_t\ge1}(2^{e_t}-4)w_t\ge0,
\tag{FR02-R1.5}
```

where $P$ is the sum of weights at positive-block starts, and the displayed
root/seam boundary terms are retained. Hence
$V>W/6-1=\delta x/(2\Lambda)-1>V_*$. Cyclic valleys are nonadjacent and one
is the root valley, so $|\mathcal V|\le K$; each nonroot $w_v<2^{-L_v}$.
Consequently $V<m_H+(K-m_H)2^{-(H+1)}$, proving R1.2, including the two
integer substitutions. Pigeonholing twenty signatures gives the stated
pair count. Each valley has $e_v=1$ and the actual successor
$2X_{v+1}=3X_v+1$; the pairs are disjoint by nonadjacency.

For R1.4, the independently reviewed FIR low-tail calculation gives
$V_{\le9}>(\mu-3)/6-u/2048$. Taking $m=\min X_t$ and comparing
$w_t\le x/X_t\le\Lambda w_t$ and
$\log(1+y)\ge y/(1+y)$ gives

```math
\Omega(\mathcal V_{\le9})\ge
\frac{3m}{3m+1}\frac{V_{\le9}}{\Lambda W}
>\frac3{20}.
\tag{FR02-R1.6}
```

Here the strict numeric comparison follows from FR02-C2/C6 and
$W=\mu+C<\mu+6$. The product of the actual successor equations proves
$\sum\Omega_t=1$. $\square$

**Discussion.** R1.2's integer count and R1.4's log mass are compatible
projections of the same physical correction; their best fixed signatures
need not be identical and cannot be charged twice. No common incoming history,
fine-phase class or full future word is inferred.

Sources and independent review: [PINE02/02](../../2026-10-06-fr02-PINE02-02-work.md),
[MAPLE02/02 RV](../../2026-10-06-fr02-MAPLE02-02-rev.md),
[FIR02/06 M15–M18](../../2026-10-06-fr02-FIR02-06-int.md),
[CEDAR12 fixed-row import](../../../cr12/2026-10-05-cr12-CEDAR12-01-rev.md).

## FR02-R5 — actual complete-reset maps and skeleton count

**Status: Proved** on **actual complete** reset blocks. For one actual
reset-to-reset block $v\to w$ with initial zero-gap run $r\ge1$ and
following complete positive-gap run $\ell\ge1$, put
$Q=\sum_{\rm positive}(g_j-1)\ge0$, $R=r+\ell$, $G=\ell+Q$,
and $Z=X+1$. Then

```math
Z_w=F_{R,G}(Z_v),\quad
F_{R,G}(Z)=2\left\lceil\frac{3^RZ}{2^{R+G+1}}\right\rceil,
\quad Z_w\in4\mathbb Z.
\tag{FR02-R5.1}
```

For a genuine reset chain with ordered skeleton $\mathcal S=((R_1,G_1),\ldots,(R_m,G_m))$,

```math
Z_{v_m}=(F_{R_m,G_m}\circ\cdots\circ F_{R_1,G_1})(Z_{v_0}).
\tag{FR02-R5.2}
```

**Bound Result.** For total reset aggregates $R,G$, the abstract number
of ordered aggregate skeletons, bounding the number of actual map types, is

```math
S(R,G)=\sum_{m=1}^{\min(G,\lfloor R/2\rfloor)}
\binom{G-1}{m-1}\binom{R-m-1}{m-1},\quad S(R,2)=R-2.
\tag{FR02-R5.3}
```

**Proof.** The independently reviewed exact block-affine defect law is

```math
Z_w=\frac{3^RZ_v}{2^{R+G}}+\mathcal D_v,
\qquad \frac12\le\mathcal D_v<2.
\tag{FR02-R5.4}
```

The resulting interval has width $3/2<2$ and therefore contains at most
one even integer; on an actual complete block existence is given, and
the only possible even value is R5.1. The next reset has $e_w=1$,
so $X_w\equiv3\pmod4$ and $4\mid Z_w$. Iterate for R5.2.
For each number $m$ of blocks, the $G_i\ge1$ total-gap compositions
number $\binom{G-1}{m-1}$, while the $R_i\ge2$ total-length compositions
number $\binom{R-m-1}{m-1}$. Sum and specialize to $G=2$ for R5.3.
$\square$

**Discussion.** $F_{R,G}$ is a necessary arithmetic transformation only
on actually realized block inputs; it is not an arbitrary-input
realizability claim. Two internal words may share $F$ while having
different legal domains. Identical maps on two inputs imply neither
identical images nor repeated actual states. A seam-crossing application
still requires actual reset endpoints in the lifted periodic extension.

Sources: [ELM02/29 M83–M86](../../2026-10-06-fr02-ELM02-29-work.md);
[ASH02/26, independent A3](../../2026-10-07-fr02-ASH02-26-rev.md).

## FR02-R6 — compulsory ARR-selected length at most 63

**Status: Proved.** This is specific to **one ARR10/ARR11-selected
genuine heavy population** $\mathcal A_\ell$ on the same root.
The accepted source selection has a common complete following positive-run
length $\ell\ge1$, source height $h\le9$, renewal $r\le47$, positive
excess $Q\ge0$, and

```math
2\ell+5Q\le3r+29,\quad
W(\mathcal A_\ell)>\frac{7781}{5440000}W,\quad
W>6000000000.
\tag{FR02-R6.1}
```

**Bound Result.** For all licensed canonical roots, all sixteen heads
and unrestricted positive exponent letters,

```math
1\le\ell\le63.
\tag{FR02-R6.2}
```

**Proof.** Assume $\ell\ge64$. The scale cone implies
$33\le r\le47$, $Q\le Q_r=\lfloor(3r-99)/5\rfloor$.
The source-oriented incoming-54-plus-outgoing-one cutset and phase factor are

~~~math
\mathscr K_{55}=\{[-z]_u,0,[z]_u,\ldots,[54z]_u\},\qquad
S_{55}=\sum_{C\in\mathscr C_{55}}2^{-a_C/u}<\frac{1046}{25},
\tag{FR02-R6.6}
~~~

where $\mathscr C_{55}$ is its half-open cell partition and $a_C$ is each
ordinary lower endpoint. Zero is a cut, so there is no additional wrap cell.
For the width multiset, put $a=53z-31u=414308493$ and
$b=24u-41z=2274365983$. Among the 53 cuts $[jz]_u$, $0\le j\le52$,
the cyclic index step $j\mapsto j+12\pmod{53}$ gives 41 gaps of width $a+b$
and 12 of width $b$, with $41(a+b)+12b=u$.
Adding three cuts splits three width-$(a+b)$ gaps into widths $a,b$;
the source cutset is a cyclic translation of the 56-cut set
$\{[jz]_u:0\le j\le55\}$. Hence its widths are $38(a+b),15b,3a$.

Write $z/u=31/53+\epsilon$, $\epsilon=a/(53u)$.
For $0\le j\le52$, $j\epsilon<a/u<1/331<1/53$, so no perturbative wrap
occurs and $[31j]_{53}$ permutes $0,\ldots,52$. A source in cell $C$
has $w_t<2^{-h-a_C/u}$. The decreasing-function integral comparison gives

~~~math
S_{55}\le\sum_{j=0}^{52}2^{-j/53}
+\sum_{j\in\{-1,53,54\}}2^{-[jz]_u/u}
<\frac{53}{2\ln2}+\frac72
<\frac{4685}{112}<\frac{1046}{25}.
\tag{FR02-R6.7}
~~~

Here $\ln2>2(1/3+1/81)=56/81$; the last cross-product gap is 27.
This is a sum of source-weight ceilings on the same actual root and cells.
For fixed cell, height and renewal, the actual root interval has
diameter $<2^{h+70}$. Write positive exponents $e_j=2+d_j$, $d_j\ge0$.
The first disagreement of two positive words after prefix excess $s$
has valuation $v_2(X-X')=r+2j+s+\min(d_j,d'_j)$.
Keep exact entries while $2j+\sum_{i\le j}d_i<h+70-r$ and
collapse all later entries into one terminal saturation symbol.
Two actual starts with the same stopped code are congruent modulo
$2^{h+70}$, hence are equal inside their common narrow interval.
This counts actual integer sources without reconstructing full words.

For $L=h+70-r$, the exact code inventory is

```math
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lfloor(L+1)/2\rfloor}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
\tag{FR02-R6.3}
```

For $0\le Q\le7$, put $S=\lfloor(L+Q)/2\rfloor$ and assume $S-Q\ge8$,
as holds for $33\le r\le46$ and the ten heights used here.
If $L+Q=2S+1$, the inventory sum is
$\binom SQ+\binom{S-1}{Q-2}+\binom{S-2}{Q-4}+\cdots$.
Successive nonzero ratios are at most
$Q(Q-1)/[S(S-Q+1)]\le14/45$.
If $L+Q=2S$, the first two stopping-depth terms combine into $\binom SQ$,
and the first remaining term $\binom{S-2}{Q-3}$ has relative size at most
$Q(Q-1)(Q-2)/[S(S-1)(S-Q+1)]\le1/9$.
The remaining ratios have the same $14/45$ bound; for $Q<3$ that tail is empty.
Summing the positive tails yields

~~~math
N(L,Q)\le
\begin{cases}
(45/31)\binom SQ,&L+Q\text{ odd},\\
(36/31)\binom SQ,&L+Q\text{ even}.
\end{cases}
\tag{FR02-R6.8}
~~~

Put $S_r=\lfloor(70-r+Q_r)/2\rfloor$.
Increasing height by two increases the binomial by at most
$(S+1)/(S+1-Q)\le16/9$, and decreases its weight by $1/4$.
For odd base parity the next height also increases $S$ by one; for even base
parity it leaves $S$ unchanged. Pairing the height strata and extending the
positive geometric tail gives

~~~math
\sum_{h=0}^{9}2^{-h}N(70-r+h,Q_r)
<
\begin{cases}
\displaystyle
\frac{45/31+(36/31)(16/9)/2}{1-4/9}\binom{S_r}{Q_r}
=\frac{693}{155}\binom{S_r}{Q_r}
<\frac{112}{25}\binom{S_r}{Q_r},&\text{odd base},\\[2mm]
\displaystyle
\frac{36/31+(45/31)/2}{1-4/9}\binom{S_r}{Q_r}
=\frac{1053}{310}\binom{S_r}{Q_r}
<\frac{17}{5}\binom{S_r}{Q_r},&\text{even base}.
\end{cases}
\tag{FR02-R6.9}
~~~

The base values induced by the scale cone are:

| $r$ | $Q_r$ | Base parity | $\binom{S_r}{Q_r}$ |
|---:|---:|:---:|---:|
| 33 | 0 | odd | 1 |
| 34 | 0 | even | 1 |
| 35 | 1 | even | 18 |
| 36 | 1 | odd | 17 |
| 37 | 2 | odd | 136 |
| 38 | 3 | odd | 680 |
| 39 | 3 | even | 680 |
| 40 | 4 | even | 2380 |
| 41 | 4 | odd | 1820 |
| 42 | 5 | odd | 4368 |
| 43 | 6 | odd | 8008 |
| 44 | 6 | even | 8008 |
| 45 | 7 | even | 11440 |
| 46 | 7 | odd | 6435 |

Thus the odd/even sums are respectively
$1+17+136+680+1820+4368+8008+6435=21465$ and
$1+18+680+2380+8008+11440=22527$.
For $r=47,Q_r=8$, the same closed inventory gives

~~~math
(N(23+h,8))_{h=0}^{9}
=(10220,15170,18955,27690,33775,48595,58060,82345,96647,135234),
\qquad
\sum_{h=0}^{9}2^{-h}N(23+h,8)=\frac{16295268}{512}<32000.
\tag{FR02-R6.10}
~~~

Multiplying the same per-cell capacities by their source-weight ceilings
and summing heights and renewals proves the selected-packet bound

```math
W(\mathcal A_\ell)
<\frac{1046}{25}
\left(\frac{112}{25}\,21465+\frac{17}{5}\,22527+32000\right)
=\frac{42834746}{5}=8566949.2.
\tag{FR02-R6.4}
```

But its compulsory mass exceeds
$583575000/68>8581985$, leaving exact positive gap
$5112272/340$. Contradiction. The root diameter bound uses only
$x<2^{75}$ and covers every lower octave; no head is dropped,
nor is a binary positive-letter alphabet imposed. $\square$

**Bound Result (narrow support corollary).** The declared support
$r=34,\ \ell=33,\ Q\le12,\ h\in\{6,7\}$
cannot carry the **whole** compulsory selected mass:

```math
\operatorname{supp}(\mathcal A_\ell)\subseteq
\{r=34,\ell=33,Q\le12,h\in\{6,7\}\}
\Longrightarrow
W(\mathcal A_\ell)<\frac{7781}{5440000}W.
\tag{FR02-R6.5}
```

**Proof.** In the bottom root octave,
$N(39,12)=7732659$ and $N(40,12)=11238045$ give
capacity $<42[N(39,12)/64+N(40,12)/128]<9\,000\,000$.
Raising root precision by $j\le3$ bits multiplies code
capacity by at most $2^j$. The required packet mass grows
by at least $2^j$ and exceeds $2^j\,9\,000\,000$
using the scale reference
$W_0=3\delta2^{71}/\Lambda>6.3\cdot10^9$.
This is the fixed-row product import in SPRUCE14 section 12 and
CEDAR12/01 A1: $\delta X_{\rm lo}>21218888209/10$ at
$X_{\rm lo}=2^{71}+3$, together with $\Lambda<1+2^{-40}$.
Indeed $W_0>3(21218888209/10)/
[(1+3\cdot2^{-71})(1+2^{-40})]>6.3\cdot10^9$.
The reference $2^{71}$ is a scale, **not** an asserted legal root.
$\square$

**Discussion.** R6.2 does not bound every positive run, reconstruct
discarded suffixes or restrict a separately selected high-future
PINE/ASH/FIR/OAK cohort. The older same-ARR $\ell\le65,67$ claims are
superseded; ASPEN/WILLOW's $\ell\ge70$ continuation is inactive
**on this selection only**.

Sources: [ASPEN02/12 ARR10](../../2026-10-06-fr02-ASPEN02-12-work.md),
[ASPEN02/13 ARR11](../../2026-10-06-fr02-ASPEN02-13-work.md),
[MAPLE02/19 SQ-r2](../../2026-10-06-fr02-MAPLE02-19-work.md),
[SPRUCE02/14 independent A1](../../2026-10-07-fr02-SPRUCE02-14-rev.md).

## FR02-R10 — conditional twelve-pair residual saturation face

**Status: Proved conditional.** This section uses the PINE/BIRCH carrier,
distinct from R6's ARR selection. Work in a lifted periodic trajectory so
seam-crossing intervals retain their actual order. Assume twelve actual
endpoint-disjoint pairs $(s_i,t_i)$, $1\le i\le12$, whose endpoints are reset
valleys. Let $c_j=U_{j+1}-U_j$. There are shared integers
$m,r,\ell_*,Q,C_{\rm first}$ satisfying

~~~math
1\le m\le5,\quad 1\le r\le84,\quad \ell_*\ge1,\quad Q\ge0,\qquad
T_m=41+53m,\quad G_m=24+31m,
\qquad
t_i-s_i=T_m,\quad
\sum_{s_i\le j<t_i}g_j=G_m,\quad
L_{s_i}=L_{t_i}=h_i\le9.
\tag{FR02-R10.1}
~~~

For every $i$, the first next reset $v_i=\nu(s_i)$ is the endpoint of
**one actual complete reset block** with initial zero-run length $r$,
complete following positive-run length $\ell_*$, and positive excess $Q$.
Its mechanical-one count is $C_{\rm first}$ on all twelve pairs:

~~~math
v_i=s_i+r+\ell_*\le t_i,\qquad
\sum_{s_i\le j<v_i}g_j=\ell_*+Q,\qquad
\sum_{s_i\le j<v_i}c_j=C_{\rm first}.
\tag{FR02-R10.4}
~~~

Every residual $v_i\to t_i$ is a concatenation of actual complete reset
blocks. The equal heights within each pair and telescoping
$g_j=c_j+L_j-L_{j+1}$ give the common residual aggregates

~~~math
R=T_m-(r+\ell_*),\qquad
G=G_m-(\ell_*+Q),\qquad
C_{\rm res}=G_m-C_{\rm first}
=\sum_{v_i\le j<t_i}c_j.
\tag{FR02-R10.5}
~~~

The absolute heights $h_i$ may differ between pairs. The synchronized first
block is part of the hypothesis; it is not inferred merely from total
$(T_m,G_m)$.

**Bound Result.** If twelve residual paths have aggregate
$(R,G)=(12,2)$ or $(13,2)$, two must share an actual-domain reset
map. This eliminates only the twelve-*distinct-map* branch.
For $(14,2)$, a no-map-collision branch requires precisely
the one-block skeleton $(14,2)$ and the eleven two-block skeletons
$((a,1),(14-a,1))$, $a=2,\ldots,12$.
Its residual starting valuation multiset is then

```math
\{v_2(X_{v_i}+1):1\le i\le12\}
=\{2,\ldots,12,\rho_*\},\quad\rho_*\in\{13,14\}.
\tag{FR02-R10.2}
```

**Bound Result.** On that same conditional $(14,2)$ face,

```math
m\in\{1,2,3\},\quad T_m\in\{94,147,200\},\quad
(R_{\rm first},G_{\rm first})\in
\{(80,53),(133,84),(186,115)\},\quad
0\le L_{v_i}\le3.
\tag{FR02-R10.3}
```

**Proof.** R5.3 gives $S(12,2)=10$, $S(13,2)=11$ and
$S(14,2)=12$. At $(14,2)$, the no-repeated-map branch saturates
all abstract skeleton types. Each first gap-one block has
$\ell=1$, $Q=0$ and $v_2(X_v+1)=r+1=a$; the one-block
case has $(\ell,Q,r)=(1,1,13)$ or $(2,0,12)$, yielding
valuation $14$ or $13$.
For completeness, the valuation of a reset's $r$-step zero run is $r+1$:
$2^r(X_{s+r}+1)=3^r(X_s+1)$, while the first following exponent greater
than one forces $X_{s+r}\equiv1\pmod4$ and
$v_2(X_{s+r}+1)=1$.
By the explicit synchronized-block hypothesis, the first block on the
$(14,2)$ rung has length $r+\ell_*=T_m-14=27+53m$ and gap sum
$\ell_*+Q=G_m-2=22+31m$;
therefore $r-Q=5+22m\le84$, forcing $m\le3$ and the three
listed first reset maps. In any length-14 mechanical factor,
the mechanical-one count $C_{\rm res}\in\{8,9\}$.
Telescoping $g_j=c_j+L_j-L_{j+1}$ across the residual
with gap sum $G=2$ yields
$L_t-L_v=C_{\rm res}-2\in\{6,7\}$;
as $L_{t_i}=h_i\le9$, $0\le L_{v_i}\le3$.
R10.5 makes $C_{\rm res}$ common to all twelve pairs.
Thus the *height gain* is common to the selected rung, but the
absolute start heights are not proved equal. $\square$

**Discussion.** These are necessary implications of an additional
twelve-pair/no-map-collision hypothesis, not a claim that such a face
occurs, is realizable, or excludes a cycle. All twelve first maps are
the same on one fixed rung only as formulas on actual domains.
Equality of maps does not imply equality of endpoint images/states.
The next finite-window question must use the actual PT2 input domain,
not arbitrary rounding-map inputs.

Sources: [PINE02/15 CO2, actual synchronized carrier](../../2026-10-06-fr02-PINE02-15-work.md),
[ELM02/29](../../2026-10-06-fr02-ELM02-29-work.md),
[ELM02/30](../../2026-10-06-fr02-ELM02-30-int.md),
[ASH02/26 independent A3](../../2026-10-07-fr02-ASH02-26-rev.md).

## Open boundary and source map

Neither the row nor any of its S129 heads is excluded. The next
nonreconstructive target is **one root, actual integer representatives,
exact fine phases, complete legal positive exponent words and shared
reset paths/closure**. Scalar phase capacities, rational closures and
repeated partial maps do not prove failure of that conjunction.
No same-witness transfer joins R6's ARR-selected packet to the
independent higher-$\ell$ populations in R10 or held R8.

[GREV1's complete FR02-family review](../../2026-10-07-fr02-GREV1-01-rev.md),
[SREV12/01](../../../cr12/2026-10-08-cr12-SREV12-01-rev.md)
and [CPR1/03](../../../cr12/2026-10-08-cr12-CPR1-03-int.md)
govern the audit/supersession boundary. The unchanged claims reuse the accepted SPRUCE14/ASH26 source audits and
[CPR1/04 independent assembly review](../../../cr12/2026-10-08-cr12-CPR1-04-rev.md).
Revision 2 implements that review's explicit carrier, finite-capacity derivation
and seam-gap corrections; the repair receipt records the delta check. No new research enumeration or
numerical rerun was performed, and frozen sources remain unchanged.
