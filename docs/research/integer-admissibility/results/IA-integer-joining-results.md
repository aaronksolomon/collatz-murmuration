# Ordered integer pieces and genuine joining

Date: 2026-10-28. Document status: canonical, scoped theoretical results.
The source theorems and final destination have the independent reviews
recorded in the integration receipt and source map. This file follows the
[results-file standard](../../results-file-standard.md).

The namespace **IAIJ** denotes integer admission and joining. The results concern
partial realizations of one fixed word, with explicitly unpaid odd transitions.
They neither construct nor exclude a nontrivial positive integer cycle.

## Common Result Context

The shortcut map is $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
A physical word $w_0\cdots w_{n-1}$ specifies its successive parities. For a
finite word $v$ of length $b$, put

```math
s(v)=\sum_{j<b}v_j,\qquad
C(v)=\sum_{j<b}v_j2^j3^{\sum_{j<r<b}v_r}.
\tag{IAIJ-C1}
```

Its affine equation is $2^bY=3^{s(v)}X+C(v)$. The least positive forward
address $A(v)\in\{1,\ldots,2^b\}$ satisfies
$A(v)\equiv-3^{-s(v)}C(v)\pmod{2^b}$. Exactly its lifts
$A(v)+2^bq$, $q\ge0$, realize the prescribed finite positive integer path.
This is the forward case of [IATI-R8.B](IA-temporal-information-results.md#iati-r8-b).
Its $b$ bits specify $b$ assigned phase positions and $b-1$ internal transitions;
the actual transition after the final bit also exists, but its successor need
not be an independently assigned next entrance.

For IAIJ-R1/R2 use coprime integers $u>1$, $0<z<u$, $n=u+z$ and
$D=2^n-3^u>1$. Define $1\le\iota<u$ by $\iota z\equiv1\pmod u$ and

```math
0<\tau=\frac zu-\log_2(3/2)\le\frac1{u\iota},\qquad
\Lambda=2^{u\tau}=2^n/3^u,\qquad G=\frac1{6(\Lambda-1)}.
\tag{IAIJ-C2}
```

Fix one original canonical maximum-walk-rooted legal bridge: integer heights
$L_t\ge0$, $L_0=L_u=0$, $M=\max_tL_t$, and

```math
r_t=[tz]_u,\quad
a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor,\quad
g_t=a_t+L_t-L_{t+1}\ge0.
\tag{IAIJ-C3}
```

There are $u$ odd positions and $g_t$ intervening even positions after odd
position $t$, so $\sum_tg_t=z$. Write $X_j>0$ for this word's unique positive
rational physical cyclic profile and $x_t$ for its odd-position values:
$2^{1+g_t}x_{t+1}=3x_t+1$. These are rational references, not assumed integers.
The dense Knight coordinates are $U_{r_t}=2^{M-L_t}x_t$.

**Imported proved foundation.** On precisely this closed nearcritical domain,
[IA-R3.43](ia-canonical-results.md#ia-r3-43) and the rational branch of
IA-R6.5 give

```math
0<U_0<\cdots<U_{u-1}<2U_0,\qquad
U_{r+1}-U_r>G,\quad 2U_0-U_{u-1}>G,\quad U_0>uG.
\tag{IAIJ-C4}
```

The source uses the original, reversed Knight boundary
$(2U_0-U_{u-1})+\sum_{r=1}^{u-1}(U_r-U_{r-1})Z^{u-r}$.
Here and below $Z$ is a polynomial indeterminate. These rational inequalities
do not assert integer admission or change the original word's normalized loss.

### Imported G1 supplied-row and sampling context

Only IAIJ-R2 and R4 use the eventual G1 construction. Its source is
[IATI-R8.C/D](IA-temporal-information-results.md#iati-r8-c), with the
original source guards, parity orientation and two-arc likelihood restriction.
The supplied rows are coprime positive-$D$ upper-convergent rows with
$0<\tau\le u^{-2}$. Set

```math
H_2=2+4/(2^\tau-1),\quad B_2=\lceil\log_2H_2\rceil,\quad
K=8\lfloor\sqrt{\log_2n}\rfloor,\quad
b_5=\lceil5\log_2n\rceil,\quad
L_{\rm cap}=\lceil\log_2(54H_2)\rceil+b_5.
\tag{IAIJ-C5}
```

The source finite-effective logarithmic estimate, IA-R2.36, gives
$B_2=O(\log n)$; the upper-convergent inequality gives
$K=o(B_2)$. This is eventual on the supplied rows, without a numerical onset.
The source sampling family has canonical maximum-walk height two, legal
primitive words, its prescribed nonunit patch and bounded temporal source
spans. Its original normalized loss $\delta_L$ and dense-zero count satisfy
$1/24-5/K<\delta_L<1/24$ and $N_{00}\ge u/200$ after the source concentration
step. All mixed addresses of proper total lengths $b_5\le a+b<n$ are
phase-injective, and all physical phases satisfy
$A_{L_{\rm cap}}(j)>54H_2$ on the selected good word. Here
$A_b(j)$ is IAIJ-C1's least positive forward address for the word starting
at physical phase $j$. The latter inequality certifies non-full-$D$; it does
not furnish a target-containing grammar.

For the original packed construction take disjoint physical cells of length
$R_n=B_2-5+32K$, with $m_{\rm pack}=n/R_n+O(1)$ retained cells.
Apart from the source's bounded exceptional patch cells,
each has an original finite positive integer path of $B_2-5$ assigned bits,
with its odd center at one of three fixed offsets $0,1,2$ from the cell start.
The required forward bits from that center have length at least $r=B_2-7$.
The original local representatives have entrance $<H_2/32$ and the same
original individual physical ceilings; their union covers $u-o(u)$ odd
positions. The rational physical profile satisfies $X_j<H_2$. These paths
are separately attained, not one globally joined integer vector.

The following quantitative sampling facts are the complete-block and
one/two-arc estimates used in the proofs of IATI-R8.C/D. They distinguish the
unconditioned law $\Pr_0$ of independent constant-weight G1 type blocks from
the product law $\Pr_{\rm pack}$ of disjoint cap-cell supervariables:

* A prescribed contiguous parity pattern of length $T$ forces at most one
  choice in each wholly contained free type block. The entropy rate is a
  fixed $h_->1/5$. Incomplete or exceptional blocks lose at most $C_0K$
  sites; constant-weight counting loses $C_1T\log K/K+\epsilon_nT$ in the
  exponent, with absolute constants and $\epsilon_n\to0$.
* For an event on at most two contiguous cyclic arcs of total length $L$,
  the packed law costs at most $12^{L/R_n+O(1)}$ relative to $\Pr_0$.
  No such estimate is imported for arbitrary scattered sites.
* The source asymmetric local-lemma calibration has short-event exponent
  $\gamma=1+1/2000$. A local $O(B_2)$-arc event meets old short events of
  total weight $O(n^{1-\gamma}\log^4n)=o(1)$; total old long-event weight is
  $O(n^{-4})$. Old short events have at most two $O(\log n)$ arcs. An old
  long event of support length $L'$ meets $O(L'/B_2+1)$ cap cells.
  The calibrated bounds retain fixed slack in the short-event exponent
  and an exponential-in-$L'$ slack for long events.
* Original loss and dense-source concentration failures have probability at
  most $\exp[-\Omega(n/\log^2n)]$ under the packed product law. The fixed
  guards hold throughout the sampling support. The summed old local-lemma
  weights are $O(n^{2-\gamma}\log^2n)$.

These are imported sampling estimates, not conclusions inferred merely from
existence of a word in R8.D. Their precise sources are RP02 DENALI2/02
§§19.3–19.7 and RP03 EIGER3/01 §§9.1, 14.2–14.3, independently checked in
FUJI3/03 §2 and FUJI3/05 §3. The deduction for the new event below includes
the conditional exposure argument, rather than assuming a conditional
version of the packed-law likelihood bound.

<a id="iaij-r1"></a>
## IAIJ-R1 — Ordered partial integer admission with independent entrance choices

**Status: Proved conditional.** **Bound Result.**
Choose $0<\varepsilon<1/2$ and integers $Q\ge1$, $B\ge M+2$ satisfying

```math
2^{M+1}Q2^B\le\varepsilon G,\qquad
k=\min\{u,1+\lfloor(u/n)(B-M-2)\rfloor\},\qquad
m=\lceil u/k\rceil.
\tag{IAIJ-R1.1}
```

Partition odd positions from the canonical phase into consecutive blocks of
$k$ positions and one possible final shorter block. For block $i$, let $t_i$
be its entrance, $k_i$ its odd count, $e_i=t_i+k_i-1$ its final odd position,
and

```math
b_i=k_i+\sum_{t=t_i}^{e_i-1}g_t.
\tag{IAIJ-R1.2}
```

This includes the last assigned odd bit. Let $y_i^{(0)}$ be the greatest lift
of its forward address strictly below $x_{t_i}$. Every entrance choice

```math
y_i(h_i)=y_i^{(0)}-2^{b_i}h_i,\qquad
0\le h_i<Q,
\tag{IAIJ-R1.3}
```

produces genuine internal paths. Complete preceding even chains by backwards
doubling from the chosen odd values. All $Q^m$ choices give different full
physical-position vectors $Y$ with positive, parity-correct, pairwise distinct
integer values, and

```math
0<\frac{X_j-Y_j}{X_j}<\frac\varepsilon u\quad(0\le j<n).
\tag{IAIJ-R1.4}
```

All even transitions and all internal odd-block transitions are true. Only the
$m$ designated outgoing odd cuts may fail. For
$\widehat U_{r_t}=2^{M-L_t}y_t$ the comparison boundary

```math
\widehat\beta(Z)=2\widehat U_0-\widehat U_{u-1}
+\sum_{r=1}^{u-1}(\widehat U_r-\widehat U_{r-1})Z^{u-r}
\tag{IAIJ-R1.5}
```

has positive integer coefficients, all greater than $(1-2\varepsilon)G$;
$\nu_2(\widehat U_{r_t})=M-L_t$ and
$0<\widehat U_0<\cdots<\widehat U_{u-1}<2\widehat U_0$.

Let $y_{e_i}$ be the final odd value of block $i$, with block indices cyclic.
The actual cut defect and its exact dependence on entrance parameters are

```math
J_i(h)=\frac{2^{1+g_{e_i}}y_{i+1}(h_{i+1})-3y_{e_i}(h_i)-1}{2}
=J_i(0)+3^{k_i}h_i-2^{b_{i+1}+g_{e_i}}h_{i+1}.
\tag{IAIJ-R1.6}
```

The cut joins iff $J_i=0$. The cyclic parameter matrix has determinant $-D$.
Fixing $h_0=0$ leaves exactly $Q^{m-1}$ assignments with one fixed numerical
root and one fixed weighted total residual, not fixed individual cuts. In
particular none is a complete joined cycle: for

```math
R_t=2^{1+a_t}\widehat U_{r_{t+1}}-3\widehat U_{r_t}-2^{M-L_t},
\qquad \omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\tag{IAIJ-R1.7}
```

the original one-lap identity is

```math
\sum_{t<u}\omega_tR_t=D(\widehat U_0-U_0)<0.
\tag{IAIJ-R1.8}
```

**Proof.** Telescoping IAIJ-C3 gives
$b_i<(k_i-1)n/u+M+2\le B$. The $Q$ downward representatives exist and are
positive: their entrance errors are at most $Q2^{b_i}$, whereas
$x_{t_i}\ge U_0/2^M>uG/2^M>Q2^B$. Put
$d_t=U_{r_t}-\widehat U_{r_t}>0$. Within a block, cancellation of affine
forcing gives, at offset $h$,

```math
\frac{d_{t+h}}{d_t}
=\frac{3^h}{2^{h+\lfloor(t+h)z/u\rfloor-\lfloor tz/u\rfloor}}
=2^{-h\tau-(\lfloor(t+h)z/u\rfloor-\lfloor tz/u\rfloor-hz/u)}<2.
\tag{IAIJ-R1.9}
```

Consequently $0<d_t<2^{M+1}Q2^B\le\varepsilon G$ for every independent
entrance choice. Adjacent dense gaps exceed $(1-\varepsilon)G$ and the
wrap gap exceeds $(1-2\varepsilon)G$; positivity follows from $U_0>uG$.
Since $U_{r_t}\ge U_0>uG$, the relative error is less than $\varepsilon/u$.
Backwards doubling preserves it and all even edges.

Every physical value is uniquely of the form
$2^{s+L_t-M}\widehat U_{r_t}$, where $s\ge0$ is its preceding zero-chain
depth. If two such values coincide, the ratio of their dense coordinates is
a power of two. Both lie in $[\widehat U_0,2\widehat U_0)$, so that ratio
must be one. Strict dense order forces the same odd position, and equal
powers force the same zero depth. This proves full physical distinctness.
Distinct entrance tuples give distinct assigned vectors.

Changing entrance $i$ by $-2^{b_i}h_i$ changes its last odd value by
$-2\,3^{k_i-1}h_i$, proving IAIJ-R1.6. The product of its diagonal
coefficients is $3^u$; the product of cyclic off-diagonal magnitudes is
$2^{\sum_i(b_i+g_{e_i})}=2^n$. Thus the determinant is $3^u-2^n$.
Finally unroll the dense affine recurrence once around the word and subtract
the rational reference recurrence. This gives IAIJ-R1.8. Its strict sign
follows from the strictly lower chosen root. It also proves the fixed-root
weighted-sum assertion. $\square$

**Scope.** The positive integer comparison boundary is not the original
canonical quotient. The residuals are a correlated image of entrance choices,
not freely assigned seam boxes or an additional original bridge cost.
Original word-level information and loss predicates are unchanged, but the
integer pieces are reselected and need not equal earlier packed representatives.

<a id="iaij-r2"></a>
## IAIJ-R2 — Counted false cuts and geometric stability on the same vector

**Status: Proved conditional.** **Bound Result.**
Fix $1/2<\kappa<1$, $\lambda=1-\kappa$. On each sufficiently late supplied
coprime upper-convergent G1/R8.D row, choose any eligible fixed word of that
class. In particular $M=2$ and $0<\tau\le u^{-2}$. Apply IAIJ-R1 with

```math
\varepsilon=1/4,\qquad Q=\lfloor u^\kappa\rfloor,\qquad
B=\lfloor\lambda\log_2u\rfloor-8,\qquad h_0=0.
\tag{IAIJ-R2.1}
```

At least $(1-o(1))Q^{m-1}=2^{(\kappa/\lambda+o(1))n}$ distinct positive
integer physical vectors have all $m$ designated short cuts false and every
other edge true. The fixed root and the original weighted residual total are
common to this family. Every such unchanged vector has full physical
separation greater than $u/48$ and the geometric stability property below.

More generally, for any vector $V=\widehat U$ from IAIJ-R1 set

```math
\Delta(V)=\min\{\min_{r<u-1}(V_{r+1}-V_r),\ 2V_0-V_{u-1}\}
>(1-2\varepsilon)G.
\tag{IAIJ-R2.2}
```

Its different physical values have separation at least $2^{-M}\Delta(V)$.
Every simultaneous real dense perturbation with

```math
\|V'-V\|_\infty<(1-2\varepsilon)G/3
\tag{IAIJ-R2.3}
```

retains positivity, strict Knight order and physical numerical distinctness.
For parity-correct positive integer values and genuine even chains additionally
require $V'_{r_t}\in2^{M-L_t}(2\mathbb Z_{>0}+1)$. Neither odd joins,
old false-cut inequalities nor original below-rational caps follow for $V'$
without a separate check. In IAIJ-R2.1 the sufficient radius is $G/6$.

**Proof.** Since $\Lambda-1\le2^{1/u}-1<1/u$, $G>u/6$. Thus
$8Q2^B\le u/32<G/4$, and headroom holds eventually. Also
$k=(u/n)\lambda\log_2u+O(1)$, so $m=\Theta(u/\log u)$.
The two coefficients in each cut equation are coprime, and their maximum
$C_i=\max(3^{k_i},2^{b_{i+1}+g_{e_i}})$ is at least $c u^\lambda$,
uniformly over all cyclic cuts. Indeed every cut has a full source or full
target block; a full source gives $3^k\ge c u^\lambda$, while a full target
has $b_{i+1}\ge(k-1)n/u-M\ge B-O(1)$.
On a $Q\times Q$ entrance square, solutions of one cut equation lie on an
integer line whose coordinate increments have maximum $C_i$. Hence at most
$1+\lfloor(Q-1)/C_i\rfloor$ pairs join. The two cuts adjacent to the fixed
root each have probability at most $1/Q$. Every other cut has probability at
most $Q^{-2}+(QC_i)^{-1}$. The union bound, not event independence, gives

```math
\Pr(\exists i:J_i=0\mid h_0=0)
\le 2/Q+(m-2)Q^{-2}+\sum_{i\text{ not root-adjacent}}(QC_i)^{-1}
=O(u^{-\kappa}+u^{1-2\kappa}/\log u+1/\log u)=o(1).
\tag{IAIJ-R2.4}
```

There are exactly $Q^{m-1}$ actual entrance choices, proving the count;
$(m-1)\log_2Q=(\kappa/\lambda+o(1))n$.

For geometry, each physical value is $2^eV_r$ for an integer $e\ge-M$.
With equal exponents, different ranks are separated by at least
$2^{-M}\Delta(V)$. With different exponents, order the larger exponent
first; the difference is at least
$2^{-M}(2V_0-V_{u-1})\ge2^{-M}\Delta(V)$.
A perturbation of radius $\delta<\Delta(V)/3$ changes adjacent gaps by at
most $2\delta$, and the wrap gap by at most $3\delta$. All remain positive;
$\Delta(V)\le V_0$ also preserves positivity. The same separation argument
then applies to $V'$. For the selected G1 vectors, $M=2$ and
$\Delta>G/2>u/12$, giving physical separation $>u/48$. $\square$

**Scope.** The G1/R8.D words are supplied, eventually defined non-full-$D$
comparators, not a target-containing description of arbitrary positive cycles.
Their original longer packed paths and these short blocks are different
realizations. The stability assertion is a property of each counted vector;
it does not make perturbations preserve its cut equations.

<a id="iaij-r3"></a>
## IAIJ-R3 — Heterogeneous capped genuine-seam center decision

**Status: Proved conditional.** **Bound Result.**
This result overrides IAIJ-C2/C4: it needs only one specified original parity
word/root and $m\ge3$ distinct, cyclically ordered, physically disjoint finite
path components. Path $i$ has a genuine forward word of length $b_i\ge1$,
possibly a zero-only predecessor chain, and entrance lifts
$A_i+2^{b_i}q_i$, where $A_i$ is its least positive forward address.
Impose all original individual phase upper ceilings. Where requested also
impose strict comparison below the same original rational profile. Their exact
allowed domain must be $0\le q_i\le Q_i$, or empty. In particular a strict
entrance comparison with $X_{j_i}$ gives

```math
Q_i^{\rm rat}=\left\lceil\frac{X_{j_i}-A_i}{2^{b_i}}\right\rceil-1.
\tag{IAIJ-R3.1}
```

Fix a subset of original seam demands. Check each one's actual intervening
parity itinerary, positive intermediate values and all additional seam phase
ceilings. Assume at most one feasible capped entrance pair per demanded seam.
There exists one simultaneous positive integer realization of the paths and
demanded seams, with pairwise distinct centers, iff:

1. Each demanded seam has a feasible pair; pins on shared centers agree.
2. Different pinned centers have different integer values; call their set $F$.
3. No individual domain is empty, and the graph on unpinned indices with edges

```math
i\longleftrightarrow A_i+2^{b_i}q\notin F,
\qquad 0\le q\le\min(Q_i,m-1)
\tag{IAIJ-R3.2}
```

has a matching covering every unpinned index. It has at most $m^2$ edges.

**Proof.** At forward offset $h\le b_i$, the physical value is affine in
$q_i$ with positive integer slope $3^{s_h}2^{b_i-h}$. A backwards zero
chain also has positive slope. All upper restrictions therefore clip to an
initial integer interval; strict clipping uses ceiling minus one. For a
genuine path, the difference from its rational reference propagates by a
positive affine multiplier, so strict below-profile comparison at the entrance
propagates; independently tighter caps must still be imposed.

The unique feasible pairs force all demanded seam pins. A solution requires
their compatibility and injectivity. Any unpinned center touches no demanded
seam. If a distinct admissible solution uses $q_i\ge m$, its first $m$ lower
lifts remain admissible under the upper-only restrictions. At most $m-1$ are
occupied by the other centers, including pinned ones. Replace that center by
an unoccupied lower lift, without changing pins or other centers. Repeating
puts all free choices in IAIJ-R3.2, proving necessity of its matching.
Conversely a covering matching plus the compatible feasible pins realizes all
paths and demanded seams with distinct centers. This proves sufficiency and
the edge bound. $\square$

**Scope.** This is an exact conditional finite decision interface, not a
nonemptiness theorem for any seam set on a target word. It proves center-only
distinctness, not distinct interiors across different unjoined paths, all
remaining seams, least-period closure or full-$D$ admission. Lower cutoffs or
other nonmonotone lift restrictions invalidate the clipping argument. The
common-cap TRIE and shortened-common-future VM2 companions are not asserted
as a newly merged theorem here.

<a id="iaij-r4"></a>
## IAIJ-R4 — A selected-word near-quadratic forbidden joining range

**Status: Proved conditional.** **Bound Result.**
On every sufficiently late supplied G1 row in IAIJ-C5, there is an absolute
fixed $\sigma>0$, independent of the row/sample, for which put

```math
r=B_2-7,\quad T=\lceil\sigma K\rceil,\quad
P_\sharp=2r-T-1,\quad L_\sharp=2r-1,\quad
H_\sharp=2^{P_\sharp}.
\tag{IAIJ-R4.1}
```

One can select a word $w_\sharp$ with all original R8.D word, loss, label,
guard, local-path and non-full-$D$ properties, and additionally

```math
A_{L_\sharp}(j_i)>H_\sharp
\quad\text{at every original packed odd center }j_i.
\tag{IAIJ-R4.2}
```

Hence no original adjacent packed pair can be genuinely joined by a positive
integer left entrance $\le H_\sharp$, even with no right-center cap. The
original separately chosen paths remain nonempty at their original much
smaller entrance bound $H_2/32$. The threshold satisfies

```math
2^{-T-15}H_2^2\le H_\sharp<2^{-T-13}H_2^2,\qquad
H_\sharp=H_2^{2-o(1)}\gg H_2.
\tag{IAIJ-R4.3}
```

This is existential word selection, not a statement about every earlier G1
sample. $H_\sharp$ is a stronger forbidden left-start range, not permitted
extra physical headroom.

**Proof: conditional tail under the original block law.** Fix a physical
origin, and expose every independent type-block variable meeting its first
$P\le C\log_2n$ parity bits. A subsequent deterministic pattern, even one
chosen from this exposed data, still fixes at most one subset in each wholly
unexposed free tail block. Only the last exposed boundary block and the fixed
exceptional patch/seam/remainder blocks remove fresh tail sites. They cost
$O(K)$, uniformly in $P$ and in the exposed values. Untouched complete blocks
retain their original independent laws. The counting estimate in the imported
context consequently gives

```math
\Pr_0(\text{specified next }T\text{ bits}\mid\mathscr F_P)
\le2^{-h_-T+C_0K+C_1T\log K/K+\epsilon_nT}.
\tag{IAIJ-R4.4}
```

This argument does not divide two unconditional pattern probabilities. It is
also not a conditional assertion about cap-cell supervariables under
$\Pr_{\rm pack}$.

Choose one fixed $\sigma$ with $\sigma/5>4C_0+4$. With
$T=\lceil\sigma K\rceil$, the final two errors in IAIJ-R4.4 are $o(K)$.
Thus the conditional probability is at most $2^{-c_0K}$ for some fixed
$c_0>0$. Eventually $P_\sharp\ge1$, and
$P_\sharp+T=L_\sharp=O(B_2)=O(\log n)<n$.

For each fixed packed cell start $s_i$, consider all three fixed possible odd
center offsets $a=0,1,2$ and the event
$E_{i,a}=\{A_{L_\sharp}(s_i+a)\le2^{P_\sharp}\}$. Conditional on the
first $P_\sharp$ bits, at most one positive integer $\le2^{P_\sharp}$ has
that initial itinerary: its least positive forward address. Its remaining
$T$ bits are its unique actual integer continuation. Apply IAIJ-R4.4 to this
data-dependent deterministic continuation and average over the exposure:
$\Pr_0(E_{i,a})\le2^{-c_0K}$.

The event occupies one contiguous arc of length $L_\sharp=O(B_2)$, hence
meets $O(1)$ cap cells. Only now apply the unconditional packed-law comparison:

```math
\Pr_{\rm pack}(E_{i,a})\le12^{O(1)}2^{-c_0K}
\le p_n:=2^{-cK}
\tag{IAIJ-R4.5}
```

for a fixed $c>0$ and all sufficiently late rows. Testing fixed offsets is
essential: the actual odd-center offset may depend on the sample.

**Proof: simultaneous avoidance with the old predicates.** There are at most
$3m_{\rm pack}=O(n/B_2)$ new events, each with $O(1)$ new neighbors in the independent
packed-supervariable dependency graph. Give each new event weight $2p_n$,
retaining the calibrated old short/long weights from IATI-R8.D. An old short
event meets $O(1)$ new events, so its neighbor product changes by $1-o(1)$.
An old long event of length $L'$ meets $O(L'/B_2+1)$ new events, so its
neighbor product loses at most $\exp[-O(p_n(L'/B_2+1))]$; this is absorbed
by its original exponential slack. A new event's old-neighbor total weight
is $O(n^{1-\gamma}\log^4n)+O(n^{-4})=o(1)$, and its new-neighbor weight
is $O(p_n)$. Thus its neighbor product tends to one and eventually exceeds
$1/2$. The asymmetric local-lemma inequalities hold for the union.

For completeness, the weighted avoidance bound used here follows from the
usual finite-product induction: if events $E_i$ with a dependency graph obey
$\Pr(E_i)\le x_i\prod_{j\sim i}(1-x_j)$, then conditioning on avoidance
of any subset of other events raises their conditional probability to at most
$x_i$. Split that subset into neighbors and nonneighbors; independence from
the latter and the inductively bounded neighbor conditional probabilities
give this inequality. Multiplying conditional avoidance probabilities gives
$\Pr(\bigcap_iE_i^c)\ge\prod_i(1-x_i)$. Here the weights tend uniformly
to zero and their sum is

```math
O\!\left(n^{2-\gamma}\log^2n+\frac n{B_2}2^{-cK}\right).
\tag{IAIJ-R4.6}
```

It follows that simultaneous old/new avoidance has probability at least the
exponential of minus a constant times IAIJ-R4.6. Both terms are
$o(n/\log^2n)$: the first uses $\gamma>1$, while the second uses
$B_2=\Omega(\log n)$ and
$\log n\,2^{-cK}\to0$. This positive probability is larger than the
original loss/dense-source concentration failure probability. Some single
sample therefore has all old properties and avoids every $E_{i,a}$,
proving IAIJ-R4.2 on the same word.

Any actual joined adjacent original packed pair follows at least
$b_i+d_i+b_{i+1}\ge2r>L_\sharp$ bits from its left entrance, where $d_i$
is the genuine intervening bit count. If that entrance were
$\le H_\sharp$, its least positive length-$L_\sharp$ address would be
no larger, contradicting IAIJ-R4.2. This proves nonjoining without a
right-center cap. Finally $H_2\le2^{B_2}<2H_2$ gives IAIJ-R4.3 directly;
$T=O(K)=o(B_2)$ gives its asymptotic assertion. $\square$

**Same-word consequence.** After selecting $w_\sharp$, apply IAIJ-R1/R2 to
that fixed word. There are at least $(1-o(1))Q^{m-1}$ short-block vectors
with all their own designated cuts false and their own geometric stability
margin. Only the word, canonical-root **physical phase location**, legal
heights and rational profile are shared with IAIJ-R4's original long paths.
The long paths need not assign any integer at the canonical-root phase or
form one full-phase vector. No common numerical root, long/short state vector,
seam conclusion, extra original cost or target-cycle coverage is inferred.

## Open boundary

The ordinary target's same-word and same-physical-integer-vector joining
remains unpaid. These results do not add a second original Green cost or turn
independent local representatives into one positive integer cyclic orbit.

## Source map and review boundary

- [DENALI3/04](../coordination/rounds/rp03/2026-10-27-rp03-DENALI3-04-prop.md),
  blob `ee8183b848112710f6ec14be2d59a1df0db9605b`, T1 and T2; read with
  [DENALI3/05](../coordination/rounds/rp03/2026-10-27-rp03-DENALI3-05-prop.md),
  blob `b87683bb42077a574f3801d346c9038f518e4ea9`.
- IAIJ-R1 and R2: [DENALI3/02](../coordination/rounds/rp03/2026-10-21-rp03-DENALI3-02-work.md),
  Entries 3/5/8; NC1 in EIGER3/02. Final independent clause-level coverage is
  [EIGER3/05](../coordination/rounds/rp03/2026-10-27-rp03-EIGER3-05-rev.md),
  blob `d88cf0d965279eec7662e80b4d458b8557fce9e5`, for OS2/ORD2, and
  [FUJI3/05](../coordination/rounds/rp03/2026-10-27-rp03-FUJI3-05-rev.md),
  blob `63d99a749beafa8ebb437d67d449b89ddf273d69`, for NC1 and its same-vector
  geometric conjunction. Neither reviewer is represented as independently
  accepting their own source mathematics.
- IAIJ-R3 is the reduced heterogeneous core approved in FUJI3/05 §4,
  from EIGER3/01 JOIN2/3 and HET1/PIN-HET1, with DENALI's independent source
  acceptance. It excludes the full author-qualified TRIE/VM2 composite.
- IAIJ-R4 is EIGER ECK1: [EIGER3/01](../coordination/rounds/rp03/2026-10-21-rp03-EIGER3-01-work.md),
  Entry 14, blob `be48fe55e61fc03a724099152e789bd5d7220e37`; independent
  source review [FUJI3/03](../coordination/rounds/rp03/2026-10-22-rp03-FUJI3-03-rev.md),
  §2, and exact changed-destination review FUJI3/05 §3. The underlying
  complete-block estimates and packed-law dependency/likelihood calibration
  are in IATI-R8.C/D and [RP02 DENALI2/02](../coordination/rounds/rp02/2026-10-18-rp02-DENALI2-02-work.md),
  §§19.3–19.7. The proof separates the original block-law conditional tail
  from the subsequent one-arc packed-law transfer. FUJI's final root-location
  correction governs the same-word consequence.
- D1 ORD1, D2 HT1/C1 and D3 COR1 remain deferred companions at their corrected
  source scopes. Final destination review and adoption are recorded in the integration receipt.
