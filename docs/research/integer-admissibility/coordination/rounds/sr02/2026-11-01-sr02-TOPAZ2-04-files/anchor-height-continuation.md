# Actual fragment anchors: height demand and its nonfiring boundary

Author: TOPAZ2 root, 2026-11-01. Analytic continuation after the registered
short-fragment calibration. Independent review is required. No research
computation or trajectory execution is used in this proof.

## 1. Same-state height interface

Use the exact hypotheses and notation of
[fragment-correction-theory.md](fragment-correction-theory.md), whose
reviewed SHA-256 is
`f16e1205ba99d0dcf12de709b5503b752a21f2b207086c886987dc632fa6db40`.
In one fixed circular representation, let `s` be the number of short
(`h<32`) fragments containing an odd source, and let `ell` be the number
of long fragments. For each of the `s` short fragments, select its actual
anchor `a_i`: the entrance for type A, the terminal state for type B.

Write `gamma_x=log(1+38/(11x))` and
`gamma_32=log(1+2/3^16)`. Since the actual minimum satisfies `m>=605`,
FC5A–B and the comparison `H_B(x)<H_A(x)` give

```math
0<C_i<\gamma_{a_i}\quad(1\le i\le s),\qquad
E<\ell\gamma_{32}+\sum_{i=1}^s\gamma_{a_i}.
\tag{AH1}
```

The anchors are the numerical states that actually constrain each piece's
correction. The count `s` does not introduce another return budget.

Fix any REAL threshold `H>m`. Let `K` count these anchor RECORDS with
`a_i<H`. All other anchors are at least H. Monotonicity gives

```math
E<\ell\gamma_{32}+K\gamma_m+(s-K)\gamma_H.
```

Thus

```math
\boxed{
K>\frac{E-\ell\gamma_{32}-s\gamma_H}{\gamma_m-\gamma_H}.}
\tag{AH2}
```

The denominator is strictly positive. A positive numerator forces records
below H. If the numerator is negative, the bound does not force any such
record. If it is exactly zero, strictness forces `K>0` as well; equality
must not be silently treated as passing.

## 2. Physical-state overlap and exact seams

Each circular boundary belongs to one incoming and one outgoing fragment.
It can be selected as an anchor twice only when the incoming piece is B
and the outgoing piece is A. No boundary is selected more than twice.
The target's least period makes distinct boundary times distinct physical
states, apart from the single identified circular root. Hence K selected
records entail at least `ceil(K/2)` distinct actual boundary states below H.
Those states are not necessarily odd, and they are not automatically E64
members. If least period were omitted, this physical-state conclusion
would require a separate distinctness hypothesis; (AH1)–(AH2) do not.

At every boundary `x_i` the exact phase identity is

```math
E=\sum_i\log\frac{x_i+s_i^{\rm in}}{x_i+s_{i-1}^{\rm out}}.
\tag{AH3}
```

This is FC6, kept with its signed contributions and its single numerical
state in numerator and denominator. It is another expression for the
existing product, not an independent inequality. Dropping a negative seam
or assigning two different heights to its incoming and outgoing records
weakens the problem. No assertion that all favorable seam assignments
can be attained by a native word is made.

## 3. Does this repair A8's mismatch?

It supplies a precise interface, but the present target information does
not force occupancy in the E64 region. There are two separate obstacles.

First, for proper-first-hit targets `m>=68059`, H=68052 is below the
actual minimum; no valid demand argument can force a visit there.
The same is true for full first hits with that high minimum.

Second, even when `m<68052`, the current assumptions do not give a useful
upper bound on `s`. Every actual word admits the one-bit representation.
In that representation `s=u=6597`, `ell=0`: the even one-bit pieces have
zero correction and are not counted in s. At H=68052,

```math
\gamma_H>\frac{38}{11H+38},\qquad
u\gamma_H>\frac1{604}>E.
\tag{AH4}
```

The first inequality is `log(1+t)>t/(1+t)`; the second reduces to the
plain positive-integer comparison `604*6597*38>11*68052+38`.
The final bound is the already adopted `eta<1/604` and `E=log(1+eta)<eta`.
Thus (AH2)'s numerator is negative in an always-available representation.
This does not prove the target avoids E64. The one-bit specialization
therefore supplies no E64 occupancy conclusion; a useful application would
need an additional proved parsing or height restriction. Nor does the
existence of a permissive representation imply
that some other representation could not contradict a target: exploiting
that alternative requires proving its existence on the SAME target.

Similarly, the unconditional one-bit capacity remains solvent over the
entire adopted minimum interval `605<=m<=960407`, because

```math
u\gamma_m\ge u\gamma_{960407}
>\frac{6597\cdot38}{11\cdot960407+38}
>\frac1{604}>E.
\tag{AH5}
```

Finally, A8's actual E64 inclusion has the additional SAME-minimum guard
`x<kappa*m-40/3`, as well as `x<=68052` and native residue conditions.
Even a successful bound on boundary states below68052 would need to
prove those conditions for the selected states before using E64 capacity.

## 4. Disposition and distinct remaining discriminator

The two-level calculation is the inherited occupancy method applied to
the new native fragment envelope. Its purpose is to test the domain match
explicitly, not to claim a new conserved resource. It shows exactly why
the effective short-fragment demand does not presently close the row:
the target is not known to admit a representation with few enough short
positive-correction pieces, or with enough constrained signed seams.

The next consequential discriminator is one of the following, with actual
target inclusion proved: (i) a canonical parsing whose count/anchor heights
are sufficiently constrained to make (AH2) binding in a certified region;
or (ii) a native same-state seam incompatibility that removes the
permissive many-short-fragment assignments. Neither an eighth-exchange
cutoff nor a duplicated product identity supplies that missing condition.

A connected rational control can test affine and height parts of this
conjunction, but cannot pay integer admission. Genuine native lifts of
that same word must retain their own root, correction shortfall and
endpoint residual; combining the rational root with a lifted native path
would change the witness.
