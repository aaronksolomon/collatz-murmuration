# SZA First-Return CRT/Amplitude Gate — Preregistration

Date: 2026-08-08

Status: preregistered computation following `SZA-R6`; no gate census inspected
at registration

Governing theorem:
[`SZA-R6`](./sparse-zero-avoidance-results.md#sza-r6-terminal-tower-first-return-crt-connector)

## 1. Question

For a canonical positive-height legal bridge, how strongly does the
source-side first-return data alone restrict a hypothetical terminal hit
before the terminal APS residual or the global rational repayment denominator
is inspected?

The probe measures the exact necessary gate supplied by `SZA-R6`. It does not
infer an integral CTF repayment for an arbitrary legal bridge. A bridge that
passes is only a terminal-hit candidate; a bridge that fails cannot be a
height-minimal terminal hit.

## 2. Frozen Rows

The calibration rows are

```math
(n,u,z)\in
\{(8,5,3),(13,8,5),(18,11,7),(21,13,8),(23,14,9)\}.
```

They permit exact comparison with the completed residual-tower census. The
held-out extension row is

```math
(n,u,z)=(27,17,10).
```

No held-out gate counts or survivor signatures are to be inspected before
the implementation and calibration identities pass.

## 3. Source-Side First-Return Construction

For every positive-height $L\in\mathcal L_{u,z}$, form

```math
\mathbf e^{\mathrm{top}}=\mathbf1_{\{L=H\}},
\qquad
\mathbf q^{\mathrm{peel}}
=\frac{2^{H-L}-\mathsf A\mathbf e^{\mathrm{top}}}{2}.
```

This source is integral and depends only on $L$. Identify its canonical top
entrances and contract each entrance-to-next-entrance interval, obtaining

```math
A_i x_{i+1}-B_i x_i=q_i^{\mathrm{FR}},
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i}.
```

The implementation must verify directly that every contracted source is
positive and that the products telescope to

```math
\prod_iA_i=2^n,
\qquad
\prod_iB_i=3^u.
```

These checks validate the source contraction only. The symbols $x_i$ remain
hypothetical positive odd entrance amplitudes until a gate admits them.

## 4. Certified Amplitude Cap

For each height, compute the exact integer

```math
Y^{\mathrm{int}}_{n,u,H}:=\lfloor Y_{n,u,H}\rfloor,
```

where $Y_{n,u,H}$ is defined in `SZA-R6b`. Floating-point flooring is
forbidden. Put $\alpha=2^{1/u}$. Rational bisection brackets $\alpha$ by
$a_-<\alpha<a_+$ using the exact tests $a_-^u<2<a_+^u$. Propagate the
positive interval through

```math
Y_{n,u,H}
=\frac{2^{H-1}}{(\alpha-1)(\alpha^n-3)}
```

and refine until the lower and upper bounds have the same floor. Cache the
certificate by $(n,u,H)$ and record its final rational endpoints.

## 5. Rank-At-Least-Three Local Gate

Suppose the top has $m_{\mathrm{top}}\ge3$ components. Each entrance $i$ is
tested as a possible minimum. With its incoming and outgoing edges, require

```math
A_->B_-,
\qquad
\left\lceil\frac{q_-}{A_--B_-}\right\rceil
\le x\le Y^{\mathrm{int}}_{n,u,H},
```

```math
x\equiv A_-^{-1}q_-\pmod{B_-},
\qquad
x\equiv-B_+^{-1}q_+\pmod{A_+},
\qquad
x\equiv1\pmod2.
\tag{CRT-A1}
```

Count the resulting residue-class representatives exactly. For every central
candidate reconstruct its adjacent amplitudes

```math
x_-:=\frac{A_-x-q_-}{B_-},
\qquad
x_+:=\frac{B_+x+q_+}{A_+},
```

and retain it only when

```math
x_-,x_+\in2\mathbb Z_{>0}+1,
\qquad
x_-,x_+\ge x,
\qquad
x_-,x_+\le Y^{\mathrm{int}}_{n,u,H}.
\tag{CRT-A2}
```

A bridge passes the radius-one gate if some possible minimum entrance retains
at least one candidate. Conditions CRT-A1--CRT-A2 are necessary for a true
terminal hit by `SZA-R6` and the adjacent CTF-R3 equations. They are not
sufficient and must not be described as terminal integrality.

For durable output, do not materialize a large candidate list. Adjacent
oddness is imposed by the exact congruences

```math
A_-x-q_-\equiv B_-\pmod{2B_-},
\qquad
B_+x+q_+\equiv A_+\pmod{2A_+}.
```

Together with central oddness these produce a generalized CRT progression.
Intersect it with the linear minimum and cap bounds and store the complete
set losslessly as `(first, last, step, count)`. The implementation must check
the first and last reconstructed triples directly.

## 6. Low-Rank Census

The ranks $m_{\mathrm{top}}=1,2$ are recorded separately and never labeled
failures of the proper-window gate.

For rank one, solve the exact full-lap equation

```math
Dx_1=q_1^{\mathrm{FR}}.
```

For rank two, compose the two contracted edges and solve the resulting exact
two-variable circuit. Record whether its unique rational amplitudes are
positive odd integers below the certified cap. This is an exact census of the
exceptional contracted language, not a proper-window argument.

## 7. Streamed Records

The probe must stream one append-only bridge row with:

1. row, ordinal, bridge, height, and top rank;
2. every contracted $(A_i,B_i,q_i^{\mathrm{FR}})$ triple;
3. certified cap floor, cross-referenced to a per-row-and-height rational
   bracket certificate;
4. possible-minimum entrances and CRT moduli;
5. CRT-A1 and CRT-A2 candidate counts and their complete compact arithmetic
   progressions;
6. rejection reason and maximum modulus-to-cap ratio;
7. low-rank exact rational amplitudes when applicable; and
8. terminal residual and terminal-hit flag, computed only after the gate
   record for calibration comparison.

Per-row summaries must include rank histograms, rejection stages, lift-count
histograms, survivor counts, modulus/cap quantiles, and overlap with terminal
and prior parity survivors.

## 8. Frozen Interpretation Rule

The first round distinguishes four outcomes:

1. **strong local rejection:** CRT-A1 or CRT-A2 leaves a small, structured
   survivor family, motivating exact survivor classification;
2. **multiple-lift concentration:** survivors are concentrated in
   $3\le m_{\mathrm{top}}\le2r_\star$, motivating a proper radius-two or
   adaptive-radius extension;
3. **low-rank concentration:** most survivors have top rank one or two,
   making their exact contracted languages the next analytic target; or
4. **weak local gate:** many profiles and amplitudes survive, showing that
   radius-one CRT/amplitude information is insufficient before any broader
   scaling run.

No absence of terminal hits is a new finding: the terminal flag is a
calibration column. No probe outcome is promoted unless it meets the
repository's independent empirical- or theoretical-result threshold.
