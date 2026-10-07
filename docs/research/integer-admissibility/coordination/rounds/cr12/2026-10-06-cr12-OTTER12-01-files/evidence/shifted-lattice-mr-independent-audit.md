# Internal independent audit: SL and the MR/SL synthesis

Objects inspected:

- `otter-milestone1.md`, MR1--MR9, object OTTER12-MR/R0.
- `otter12-helper-shifted-lattice.md`, SL1--SL10.
- Root's proposed synthesis, received through the internal collaboration task.

This helper did not coauthor either input. No numerical computation or remote
publication. The conclusions below are independent analytic dispositions,
not canonical integration.

## Disposition

**Accept the algebraic SL claims and the proposed inversion/range synthesis at
their exact hypotheses.** The range conclusion admits the direct successor
sharpening displayed below. The SL source-imported window estimates retain
their cited source hypotheses; this audit does not independently promote
those source theorems.

Use distinct letters throughout:

```math
a=\gcd_i(e_i-1),\quad Q=2^a-1,\quad
G=\gcd_i\frac{X_i+1}{2},\quad
g_{\rm row}=\gcd(u,z).
```

The target is one nontrivial least-period positive integral odd-state cycle.
The numerical minimum is `m=min S`; no canonical-root identification is used.

## 1. SL algebra checks

Some exponent is one: otherwise every state greater than one would decrease
strictly, while a nontrivial least-period cycle cannot contain one. Some
exponent exceeds one, so `a` is positive even though some entries `e_i-1`
are zero.

For `Y_i=(X_i+1)/2`, the exact recurrence is

```math
2^{e_i}Y_{i+1}=3Y_i+2^{e_i-1}-1.
```

Therefore `G` divides every offset, hence `G|Q`. For any fixed phase, any
divisor of `gcd(Y_t,Q)` propagates forward around the entire cycle, because
the offsets are multiples of `Q` and 2 is a unit modulo `Q`. This proves

```math
G=\gcd(Y_t,Q)\quad\text{at every phase}.
```

Iteration modulo `Q` gives `Q|D Y_t`; Bezout across all phases yields
`Q|DG`, and therefore `Q/G|D`. In particular,

```math
\gcd(D,Q)=1\Longrightarrow G=Q.
```

This is the exact nonabsorption hypothesis needed for the synthesis. Prime
`D` implies it only after `Q<D` (or another coprimality argument) is supplied.

For the state-difference span

```math
B_S=\gcd_{i,j}|X_i-X_j|,
```

the exponent-one step forces the common residue modulo `B_S` to be `-1`.
Thus `B_S|2G`, while `2G` divides every difference. Hence `B_S=2G`.
All states consequently lie in the same residue `-1 mod 2G`.

The modular sharpness construction SL10 also checks: with
`q=gcd(D,Q)` and `R=Q/q`, the classes
`Y_t=(3/2)^t R mod Q` close. Because `q` is coprime to 6,
`gcd((3/2)^t R,Q)=R`. Any 3-primary part of `Q` already lies wholly in `R`.
This is sharpness for the stated modular relaxation, not an ordinary cycle.

The variance substitution in SL9 is the standard spacing formula with
spacing `2G`, giving `G^2 u(u^2-1)/3`. Intersecting that lattice with existing
modulo-6 classes uses `lcm(2G,6)` and one compatible CRT residue. No separate
additive moment budget arises.

## 2. MR representation checks relevant to the synthesis

The normalized values `M(X)=X/2^{h(X)}` are distinct by oddness. The
normalized preimages `A(X)=(3X+1)/2^{h(X)}` are distinct by successor
injectivity. Their two normalized image intervals are disjoint, which gives
the exact factorization `pi=R_z sigma` with the sign/orientation shown in MR4.

The permutation-cycle argument gives

```math
I=\operatorname{inv}(\sigma)\ge g_{\rm row}-1,
\qquad I\equiv g_{\rm row}-1\pmod2.
```

Thus `g_row>1` really forces at least one inversion on the same witness;
coprime rows need not have an inversion.

For an inversion, actual height difference `d` and odd positive offset `Delta`
satisfy

```math
Y=2^dX+\Delta,\quad d\ge3,\quad
0<3\Delta+1<2^d.
```

The strict inequality also proves the useful decoder exactly:

```math
e(Y)=v_2(3Y+1)=v_2(3\Delta+1)<d.
```

The boundary equality `3Delta+1=2^d` would give identical odd successors,
so cannot occur in the least-period cycle.

## 3. Accepted root synthesis

Assume now `a>=2` and `gcd(D,Q)=1`, so `G=Q`. Since both states are
`-1 mod 2Q`,

```math
\Delta\equiv2^d-1\pmod{2Q}.
```

If `d<=a`, the least positive member of this residue class is `2^d-1`,
which exceeds the strict inversion upper bound `(2^d-1)/3`. Hence such
an inversion is impossible.

If `d=a+1`, then `2^d-1=2Q+1`. The only positive member of the residue class
below `(2Q+1)/3` is `Delta=1`. But `d>=3` then gives

```math
e(Y)=v_2(3\Delta+1)=2,
```

contradicting `e(Y)=1 mod a`. The same argument excludes `Delta=1` at any
inversion. Therefore

```math
\boxed{d\ge a+2,\qquad\Delta\ge3.}
```

Combined with the forced inversion for `g_row>1`, this proves the proposed
bound

```math
\boxed{\max S\ge2^{a+2}m+3.}
```

## 4. Direct successor sharpening

At the smallest surviving height difference `d=a+2`,

```math
2^d-1=4Q+3,\qquad
\Delta\equiv3\pmod{2Q},\qquad
\Delta<(4Q+3)/3.
```

These conditions force `Delta=3` uniquely. Its actual outgoing exponent is
one, and its actual successor is

```math
T(Y)=\frac{3(2^{a+2}X+3)+1}{2}
=3\cdot2^{a+1}X+5.
```

If instead `d>=a+3`, the state itself obeys

```math
Y\ge2^{a+3}m+3
>3\cdot2^{a+1}m+5
```

for `a>=2` and positive `m`. Thus the stronger uniform consequence under
exactly the same hypotheses is

```math
\boxed{
g_{\rm row}>1,\ a\ge2,\ \gcd(D,2^a-1)=1
\quad\Longrightarrow\quad
\max S\ge3\cdot2^{a+1}m+5.
}
```

Optional additional equality-case observation: if `a>=4`, the next exponent
in the `d=a+2, Delta=3` case would be exactly four, since

```math
3T(Y)+1=16\bigl(9\cdot2^{a-3}X+1\bigr)
```

has odd bracket. This violates `e=1 mod a`, so the minimum-height case is
absent for `a>=4`. The uniform displayed sharpening does not depend on this
additional observation.

## 5. Scope and remaining freedom

- `a=1` is a real non-firing case. There `Q=G=1`, and inversion offsets one
  remain possible; the new sharpening must not be applied.
- `g_row=1` remains a real non-firing case for forced inversion. A parity
  constraint alone permits zero inversions.
- If `gcd(D,Q)>1`, the unconditional residue is modulo `2G`, where `G`
  may be smaller than `Q`. The same numerical height cutoff is not licensed.
- The result is a conditional restriction on the diameter of one genuine
  integral state set. It is neither a second independent divisibility gate
  nor generic all-row exclusion.
- The exact algebraic statements are independently accepted here. Novelty
  over all repository and external results is not established by this audit;
  root should retain the stated AOP/RBN comparison and source scope.
