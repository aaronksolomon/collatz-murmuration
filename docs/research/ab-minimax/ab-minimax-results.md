# AB Minimax — Results

Date: 2026-07-16
Status: canonical standalone results file

Notation repair (2026-07-17): the AB block-gap word is written
$\boldsymbol\gamma=(\gamma_j)_j$. Earlier proofs and work notes use the
historical name $g=(g_j)_j$; those symbols denote the same object. The symbol
$g_j$ is reserved in current IA documents for the closure gap
$(R_j-X_j)/H$.

This file records the proved fixed-row AB minimax theorem and its reusable
supporting results. The expanded proof is
[`ab-minimax-proof.md`](./ab-minimax-proof.md); discovery history is preserved
in [`ab-minimax-development-notes.md`](./ab-minimax-development-notes.md).

## 1. Setting

Let a cyclic binary word have length $n$, one-count $u$, zero-count $v=n-u$,
and positive denominator

```math
D=2^n-3^u>0.
```

Its unique rational cyclic profile is denoted
$x(w)=(x_0(w),\ldots,x_{n-1}(w))$, and its floor is

```math
m(w)=\min_i x_i(w).
```

This file concerns the strip

```math
v\le u<2v.
```

Put $A=10$ and $B=110$. The row forces the block counts

```math
a=2v-u,
\qquad
b=u-v,
```

because $a+b=v$ and $a+2b=u$.

## 2. Boundary Reduction

### AB-R1 — Minima occur at $01$ boundaries

**Status: Proved.** In a positive cyclic profile, every minimum coordinate is
at a $01$ boundary and every maximum is at a $10$ boundary.

**Proof.** If a minimum had outgoing bit $0$, its successor would be
$x_i/2<x_i$. If its incoming bit were $1$, its predecessor would be
$(2x_i-1)/3<x_i$. The maximum statement is the reversed argument. $\square$

Write a boundary-to-boundary run as $1^r0^s$ with $r,s\ge1$ and shift by
$y=x+1$. Its map is

```math
F_{r,s}(y)=\frac{3^r}{2^{r+s}}y+1-2^{-s}.
```

The full-cycle multiplier is $3^u/2^n<1$. Replacing a local arc by one with
the same multiplier and a larger additive term strictly raises the entrance
fixed point; every unchanged complementary boundary rises because all arc
maps are increasing.

## 3. Outer Ascent To The $A/B$ Class

### AB-R2 — Zero-defect ascent

**Status: Proved.** If a word in the theorem strip contains a zero-run of
length at least two, a count-preserving local move strictly raises its global
floor.

**Proof.** If a block has $r,s\ge2$, use

```math
(r,s)\longmapsto(r-1,1),(1,s-1).
```

The multiplier is unchanged and

```math
F_{1,s-1}\!\circ F_{r-1,1}(y)-F_{r,s}(y)=2^{-(s+1)}>0.
```

The inserted boundary is no lower than the smaller old endpoint. Otherwise
each long zero-run is $(1,s)$, $s\ge2$. Since $u\ge v$, an earlier one-run has
length at least two; transporting one one-bit through the intervening
$A=(1,1)$ blocks gives

```math
L_rA^kC_s\longmapsto L_{r-1}A^{k+1}C_{s-1},
```

where $L_r=(r,1)$ and $C_s=(1,s)$. Since

```math
A^k(y)=2+\left(\frac34\right)^k(y-2),
```

the new-minus-old exit is

```math
\frac{2^{-s}}8\left(16-9\left(\frac34\right)^k\right)>0.
```

The inserted $A$-iterates lie between their entrance and the fixed point $2$,
so they do not cross below the old local floor. Equality would force the
alternating $\{1,2\}$ orbit, incompatible with the defect. Thus the global
floor rises strictly. $\square$

### AB-R3 — Long-one-run ascent after zero cleanup

**Status: Proved.** Suppose every zero-run has length one. If some one-run has
length at least three, a count-preserving local move strictly raises the
global floor.

**Proof.** Put

```math
G_r(y)=F_{r,1}(y)=\frac{3^r}{2^{r+1}}y+\frac12.
```

Because $u<2v$, a run of length at least three forces a later run of length
one. Transfer one one-bit forward across intervening runs $q_j\ge2$:

```math
(r,q_1,\ldots,q_k,1)
\longmapsto
(r-1,q_1,\ldots,q_k,2).
```

The multiplier is unchanged, while the exit increases by

```math
\frac3{16}\left[
1+\sum_{j=1}^k\prod_{t=j}^k\frac{3^{q_t}}{2^{q_t+1}}
\right]>0.
```

For $r\ge2$ and $y>1$, $G_r(y)>y$, so every new interior boundary stays above
the arc entrance. The local and complementary floors therefore rise. $\square$

### AB-R4 — Reduction of every row maximizer to $A/B$

**Status: Proved from AB-R2–AB-R3.** Every maximizer of $m(w)$ in the strip is
a cyclic arrangement of $a=2v-u$ copies of $A$ and $b=u-v$ copies of $B$.

**Proof.** Repeated AB-R2 moves remove all long zero-runs; repeated AB-R3 moves
remove all one-runs longer than two. Either move would strictly improve a word
that still admitted it, so a maximizer has only blocks $10$ and $110$. The row
counts give the displayed $a,b$. $\square$

## 4. Inner Mechanical Minimax

Assume $b>0$ and encode an $A/B$ necklace by gaps

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{b-1}),
\qquad
\gamma_j\ge0,
\qquad
\sum_j\gamma_j=a,
```

where $\gamma_j$ counts the $A$ blocks after the $j$th $B$. Define

```math
\gamma_j^\uparrow
=
\left\lceil\frac{(b-j)a}{b}\right\rceil
-\left\lceil\frac{(b-j-1)a}{b}\right\rceil.
```

With $\zeta=x-1/3$, the $j$th composite gap block
$BA^{\gamma_j}$ acts by

```math
G_{\gamma_j}(\zeta)
=
\left(\frac98\right)\left(\frac34\right)^{\gamma_j}\zeta+\frac23.
```

For predecessor sums $A_{i,\ell}=\sum_{r=1}^{\ell}\gamma_{i-r}$, put

```math
R=\left(\frac34\right)^a\left(\frac98\right)^b
=\frac{3^u}{2^n}<1,
\qquad
\beta=\frac{2/3}{1-R}.
```

Expanding the closed affine composition gives the exact boundary formula

```math
\zeta_i(\boldsymbol\gamma)
=
\beta\left[
1+\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}
\right].
```

### AB-R5 — Ceiling-root lemma

**Status: Proved.** Every cyclic gap vector has a root $i_*$ satisfying

```math
A_{i_*,\ell}\ge\left\lceil\frac{\ell a}{b}\right\rceil
\qquad(1\le\ell<b).
```

**Proof.** Let

```math
S_j=\sum_{r=0}^{j-1}\left(\gamma_r-\frac ab\right),
\qquad S_0=S_b=0,
```

and choose $i_*$ at a cyclic maximum of $S$. Then
$A_{i_*,\ell}-\ell a/b=S_{i_*}-S_{i_*-\ell}\ge0$. Integrality supplies the
ceiling. $\square$

### AB-R6 — Mechanical equality profile

**Status: Proved.** At root zero of $\boldsymbol\gamma^\uparrow$,

```math
A_{0,\ell}=\left\lceil\frac{\ell a}{b}\right\rceil.
```

Every length-$\ell$ arc sum is either $\lfloor\ell a/b\rfloor$ or
$\lceil\ell a/b\rceil$.

**Proof.** The first identity telescopes from the definition of
$\boldsymbol\gamma^\uparrow$. Every other arc sum is a difference
$\lceil x+\ell a/b\rceil-\lceil x\rceil$, hence has one of the two displayed
values. $\square$

### AB-R7 — Sharp inner $A/B$ minimax

**Status: Proved.** Among all $A/B$ necklaces with counts $(a,b)$,

```math
\max_{\boldsymbol\gamma}\min_i x_i(\boldsymbol\gamma)
=\min_i x_i(\boldsymbol\gamma^\uparrow).
```

**Proof.** AB-R5 and $0<3/4<1$ give, for every $\boldsymbol\gamma$,

```math
\min_i\zeta_i(\boldsymbol\gamma)
\le
\beta\left[
1+\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil\ell a/b\rceil}
\right].
```

AB-R6 says root zero of $\gamma^\uparrow$ realizes every ceiling simultaneously;
all its other roots have no larger predecessor sum and hence no smaller value.
Thus its trough equals the displayed envelope. Adding $1/3$ proves the claim.
$\square$

## 5. Main Result

### AB-R8 — AB Minimax Theorem

**Status: Proved.** Fix $v\le u<2v$ and $D>0$. Let $w_A$ be the all-$A$
necklace if $b=0$, and otherwise the cyclic upper-mechanical arrangement of
$a=2v-u$ copies of $A$ and $b=u-v$ copies of $B$. Then

```math
\boxed{
m(w_A)
=
\max_{\substack{w\in\{0,1\}^n\\\sum_iw_i=u}}m(w).
}
```

**Proof.** AB-R4 reduces every row maximizer to the forced $A/B$ class. If
$b=0$ that class has one necklace. If $b>0$, AB-R7 selects the upper-mechanical
necklace. $\square$

## 6. Scope And Interfaces

AB-R8 is an exact fixed-row extremal theorem. It identifies the largest
possible rational-cycle floor; it does not assert that the AB word, or any
other word in the row, is integer-admissible. It supplies the extremal import
used by the finite cycle-bound proof and the canonical reference geometry used
by the Integer Admissibility program.

The theorem is proved only in $v\le u<2v$ with $D>0$. Hamming-neighborhood,
Green-loss, and integer-supply results belong to their separate result files
and are not consequences of AB-R8 alone.
