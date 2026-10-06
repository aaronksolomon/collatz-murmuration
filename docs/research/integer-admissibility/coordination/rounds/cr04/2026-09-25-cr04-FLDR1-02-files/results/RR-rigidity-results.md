# Common-source arithmetic rigidity and residual mixing

Date: 2026-09-25. Status: Proved on the stated frozen CR03-R1 domain.
This file follows the [results standard](../../../../results-file-standard.md).
Verification and source-version receipt: [FLDR1/02][audit].

## Common Result Context

Use the [screened carrier][r1] and its [saturated predecessor][r0], unchanged:

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1\in\{0,1\}.
```

Fix a positive-rise original all-rise record $\theta$, its original anchors
$A$ and heights $h_t$, and ONE CR03-R1 witness at an original integer tuple.
Write its common finite distribution as

```math
y_t=\sum_L\pi_L2^{-L_t},\quad \pi_L>0,\quad\sum_L\pi_L=1,
\qquad v=\operatorname{Green}(y),\qquad
2^{1+a_t}v_{t+1}-3v_t=y_t.
```

Every supporting $L$ is legal and has the SAME complete record/histogram,
joint tuple-conditioned original-neighbor heights and named global screens.
The original states $x_t=2^{h_t}v_t$, $t\in A$, are positive odd integers,
prime to three and pairwise distinct. An individual supporting profile need
not have the mean root $x=v_0$, and need not itself be a zero.

Consecutive original anchors partition the cycle. Non-rising intervals are
nonincreasing on every supporting profile. All statements about fixed heights
below concern agreement WITHIN this witness, not agreement between different
roots or tuples. The mechanical singleton is already covered by its inherited
model and is not a new exclusion here.

## RR-R48 — local arithmetic, conservation and compact witnesses

### RR-R48.1 — original-neighbor local rigidity

Every constant-height original-anchor corridor is fixed profile-by-profile.
So is every nonincreasing corridor $p<q$ with
$h_p-h_q=1$ and $q-p\le4$. Original observed rising edges are fixed as well.
No second generation of neighbor tests is required.

**Proof.** The original successor of $p$ has the predicted singleton height
and actual odd-unit state. The original predecessor of $q$ can have only the
two adjacent heights in this corridor. Its necessary predicate is

```math
[2^{1+a_{q-1}+h-h_q}x_q]_9\in\{4,7\}.
```

The residues for adjacent heights differ by multiplication by two, and
$2\{4,7\}\bmod9=\{8,5\}$ is disjoint from $\{4,7\}$. Thus at most one
height is possible; R1's COMMON support fixes it on every atom. The predecessor
state $(2^e x_q-1)/3$, $e=1+a_{q-1}+h-h_q\ge1$, is a positive odd unit.
There is at most one site between these established first/last hidden sites.
If their heights agree, monotonicity fixes it. Otherwise their heights are
$b,b-1$, $b\ge1$.

For that isolated site $i$, put $X=2^b v_{i-1}$, $Z=2^{b-1}v_{i+1}$,
$d=2^{1+a_{i-1}}$ and $c=2^{1+a_i}$. Both outside states are actual odd
integers and $3\nmid Z$. The common recurrence gives

```math
N:=2^{b+1}y_i=4cZ-\frac{6(3X+1)}d\in\mathbb Z,
\qquad 2\le N\le4,\qquad N\not\equiv0\pmod3.
```

Integrality follows from $d\in\{2,4\}$ and $3X+1$ even. Hence $N$ is two
or four. The mean source is an endpoint of its two-level interval, so EVERY
positive-weight atom has that height. This proves the claim, retaining the
right-port unit condition rather than silently replacing it by oddness. QED.

### RR-R48.2 — bridge localization and the forest consequence

Remove the intervals fixed by RR-R48.1 (or other proved within-witness
rigidity). The remaining nonincreasing corridors have disjoint hidden
interiors. For corridor $k$, let its length in hidden sites be $\ell_k$ and
its endpoint height interval be $I_k=[b_k^-,b_k^+]\cap\mathbb Z$.
Form the conservative bipartite graph $G$ with corridor vertices $k$, height
vertices $0,\ldots,H$, and edges $(k,h)$ for $h\in I_k$.
For an atom, let $\operatorname{cnt}_{k,h}(L)$ count its hidden sites at $h$.

Every graph-bridge count is identical in all supporting profiles. In particular,
if ALL edges incident to a corridor are bridges, its entire hidden sequence is
fixed. All possible count differences lie on graph cycles.

**Proof.** The same corridor lengths and residual histogram give, for any two
atoms,

```math
\sum_h\Delta\operatorname{cnt}_{k,h}=0\quad\forall k,
\qquad \sum_k\Delta\operatorname{cnt}_{k,h}=0\quad\forall h.
```

Orient edges from corridors to heights. These differences have zero divergence.
Deleting a bridge and summing divergence over one resulting component leaves
only the signed bridge difference, so that difference is zero. If every count
of a corridor agrees, its nonincreasing order determines the whole sequence.
The graph may contain extra allowed edges; this can weaken the certificate,
not make a bridge conclusion unsound. QED.

If $G$ is a forest, all supporting profiles are identical. Thus the witness is
$y=2^{-L}$ for a legal profile in the SAME record and
$\rho(L)=Dx$: it is an actual zero. Conversely, every such zero supplies its
R1 point mass. This gives exactness of the R1-to-zero comparison, not exclusion, on records
whose residual graph is a forest for every admissible tuple. A single residual corridor is a special case.
A nonconcentrated witness therefore requires a count-exchange cycle; this is
not a complexity lower bound for genuine point-mass zeros.

A fixed count at only SOME heights does not establish a fixed interior segment
with integer endpoints. Use complete fixed corridors, or supply an additional
endpoint argument, before invoking integer-island tests.

### RR-R48.3 — exact interval rank and sparse periodic existence

The following refinement uses FULL intervals $I_k$, not punctured support
sets. Include isolated height vertices. Define

```math
\operatorname{cut}_h=\#\{k:b_k^-\le h<h+1\le b_k^+\},
\qquad r_{\rm ex}=|E(G)|-|V(G)|+\operatorname{comp}(G).
```

**Bound Result.** The exact rank and variation bounds are

```math
r_{\rm ex}=\sum_{h=0}^{H-1}(\operatorname{cut}_h-1)_+,
\qquad
k_{\rm var}\le\sum_{h:\operatorname{cut}_h\ge2}\operatorname{cut}_h
\le2r_{\rm ex},
```

where $k_{\rm var}$ is the number of corridors that actually vary among the
chosen supporting profiles. Consequently there is ANOTHER full R1 witness at
the SAME root and original tuple with at most $2r_{\rm ex}+1$ whole legal
profiles and positive rational weights. This preserves the tuple, not
necessarily the original mean source.

**Proof of localization.** Height connectivity in $G$ is the connectivity of
the height line with edge $h$--$h+1$ present when $\operatorname{cut}_h>0$.
Every corridor has a nonempty interval, so
$\operatorname{comp}(G)=H+1-\#\{h:\operatorname{cut}_h>0\}$.
Counting edges gives the displayed rank formula. Set
$T_{k,h}(L)=\sum_{j>h}\operatorname{cnt}_{k,j}(L)$.
Outside cuts crossed by $k$, $T_{k,h}$ is zero or $\ell_k$ and cannot vary.
The residual histogram gives $\sum_k\Delta T_{k,h}=0$; a uniquely crossed
cut therefore cannot vary either. A corridor crossing no shared cut has all
its counts fixed. Finally $c\le2(c-1)$ for every integer $c\ge2$, proving
the two bounds. QED.

**Proof of sparse existence and all-gate preservation.** Each varying
corridor contributes one scalar Green innovation between its original
endpoints. All other innovations agree across the atoms. The cyclic transfer
multiplier is $3^u/2^n\ne1$, so the complete periodic anchor response is an
affine rational function of these $k_{\rm var}$ innovations. The images of
the original atoms therefore have affine dimension at most $k_{\rm var}$.
Finite affine-dependence elimination represents the same tuple by at most
$k_{\rm var}+1$ affinely independent images. Their coordinates and the target
are rational; the resulting unique barycentric weights are rational.

The selected atoms are a SUBSET of the original joint screened support.
They retain every per-profile record, neighbor and global condition. The
replacement has the same original tuple, hence the same root-loss/metadata
gates, odd-unit/distinct states, observed cylinders and both injections.
Original PRE convex supports persist; original SUC singletons and their
predicted states persist. The remaining one-point, joint cap, variation and
residual-inventory screens are functions of that same tuple, predictions and
record. These are precisely the clauses of [CR03-R0][r0] and [R1][r1]; no
additional mean functional is silently discarded. Thus the replacement is a
full R1 witness. This claim does not automatically extend to a stronger model
with new source-dependent conditions. QED.

### Scope controls

At $r_{\rm ex}=1$ only two corridors may vary, across one shared adjacent-height
cut, and three atoms suffice for EXISTENCE at a tuple. This does not provide
a finite universal weight alphabet, a root, or an admitted tuple.

Count-cycle rank does not bound the source hull's affine dimension. Two
ordered blocks of $m$ cells, with high counts $k$ and $m-k$, $0\le k\le m$,
have count graph $K_{2,2}$ of rank one. Consecutive occupancy differences are
$e_{A,k}-e_{B,m-k+1}$, $1\le k\le m$, with disjoint supports. Their source
hull is an $m$-simplex; its barycenter requires all $m+1$ vertices. This is a
legal ordered-source geometry example, not a full-R1 survivor.

## Attribution and prior relationship

RABT2 C1/C2 supplies the local arithmetic and original-port interface, with
independent FOX2/COBR2/HAWK2 checks. HAWK2 H1--H3 and H8 supply the common
histogram forest/bridge theorem; WOLF2, BEAR2 and RABT2 independently accepted
H8. HAWK2 H9--H11 supply the interval-rank/sparse-existence refinement and its
dimension boundary; FLDR1 independently checked their proofs and the complete
old-clause preservation. These are consolidated consequences, not separate
counts of the same discoveries. Circulation cuts and finite-dimensional convex
sparsification are imported elementary arguments, not claims of historical
novelty. The full source and review mapping is in [FLDR1/02][audit].

[r1]: RR-screened-carrier-model.md
[r0]: RR-saturated-carrier-model.md
[audit]: ../../../coordination/rounds/cr04/2026-09-25-cr04-FLDR1-02-rev.md
