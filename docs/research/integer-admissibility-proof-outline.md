# Integer Admissibility Proof Outline

Date: 2026-06-17

Purpose: theorem-facing outline for the integer cycle admissibility bound
program.  This is not a completed proof.  It records the current best proof
path, the status of each required lemma, and the remaining proof debts.

Detailed development logs:

- `integer-admissibility-program-status-2026-06-17.md`
- `step3-closure-cocycle-proof-sequence.md`
- `step3-closure-cocycle-probe-log.md`
- `step3-integer-itinerary-ab-mismatch-spike.md`
- `step3-centered-envelope-working-log.md`

## Executive Shape

The current proof route is:

```text
integer cycle candidate
  -> AB-centered stability and high-floor dangerous cell
  -> low-entry / integer-contact suffix
  -> zero high triangular address tail
  -> integer-itinerary suffix of q_B
  -> affine suffix form X_{B+t}=P_t X_B+H_t
  -> shifted AB-ridge lower-hull margin
  -> fixed-size centered AB defect
  -> contradiction to AB-centered stability.
```

The Step 4 relation has sharpened substantially.  The current target is not a
split by suffix-minimum phase and not a preselected high-ridge/tau certificate.
It is a single convex shifted-hull lower bound.

## Coordinates

For a parity word $w$ in row $(n,u)$:

- $X_j(w)$: cyclic fixed coordinate profile;
- $m(w)=\min_jX_j(w)$;
- $h_w(j)=X_j(w)-m(w)$;
- $m_A$: AB floor in the same row;
- $h_A(j)=X_A(j)-m_A$;
- centered negative AB-envelope defect

  ```math
  G_A^-(w)
  =
  \frac{1}{m_A}\max_j\left(h_A(j)-h_w(j)\right)_+.
  ```

On a zero-address suffix $J=[B,N)$, $N=n-C$, write

```math
X_{B+t}=Y_t(X_B)=P_tX_B+H_t,\qquad 0\le t<N-B.
```

For floor gate $f$ and suffix upper gate $M$, define the admissible suffix
band

```math
I_s(f,M)
=
\left\{
X:f m_A\le\min_{j\in J}Y_j(X)\le M m_A
\right\}.
```

Define the shifted AB-ridge margin

```math
\mu_s(X;f)
=
\max_{j\in J}
\left[
f+\frac{h_A(j)}{m_A}
-
\frac{Y_j(X)}{m_A}
\right].
```

If $m(w)\ge f m_A$, then

```math
G_A^-(w)\ge\mu_s(X_B;f).
```

This is now the central Step 4 object.

## Lemma Ledger

### Lemma 1: Cycle-To-Dangerous-Cell Reduction

**Statement.**  Any surviving large integer cycle candidate may be placed in
an AB-like dangerous cell with:

```math
m(w)\ge f m_A,
\qquad
G_A^-(w)\le C_{\text{AB}}/n,
```

for fixed $f>0$ and row-scale constant $C_{\text{AB}}$.

**Role.**  Supplies the global floor lower bound needed by the shifted-margin
closure and the centered stability contradiction.

**Status.**  Partly available from AB minimax / Green / centered stability
work, but not yet imported as a clean theorem in these coordinates.

**Proof Route.**  Reuse AB-centered stability and floor-loss machinery only in
the coordinates $m(w)/m_A$ and $G_A^-(w)$.

**Debt.**

- State exact hypotheses under which a cycle survivor must satisfy
  $G_A^-(w)\le C_{\text{AB}}/n$.
- Fix the admissible floor gate $f$ and whether $f=0.15$ is theorem-facing or
  merely calibrated.
- Separate asymptotic row argument from finite-front exceptions.

### Lemma 2: Low-Entry / Integer-Contact Suffix

**Statement.**  The integer-contact part of a surviving cycle candidate
forces a long zero-address suffix:

```math
\ell_j=0\qquad(B\le j<N=n-C).
```

Equivalently, the high suffix is an ordinary accelerated integer itinerary of
the triangular quotient $q_B$.

**Role.**  Converts the full cycle problem into exact suffix algebra.

**Status.**  The equivalence between zero high triangular address and integer
itinerary is essentially established in `step3-closure-cocycle-proof-sequence.md`.
The reduction from a cycle candidate to this suffix hypothesis remains a proof
debt.

**Proof Route.**

Use triangular address bits:

```math
R=\sum_{t=0}^{n-1}\ell_t2^t.
```

Low entry $R<2^B$ is equivalent to $\ell_t=0$ for all $t\ge B$.  On those
indices, the triangular quotient update reduces to the ordinary accelerated
map:

```math
q_{j+1}=C_{w_j}(q_j).
```

**Debt.**

- Tie low entry / supplied integer-contact hypotheses back to the actual cycle
  criterion.
- Decide whether the theorem assumes low-entry as a conditional admissibility
  lemma or derives it from a prior integer-contact theorem.
- Specify $B,C$ growth regime.

### Lemma 3: Suffix Congruence Fixes `q_B`

**Statement.**  Let $s=w_B\cdots w_{N-1}$ have length $L=N-B$.  The integer
itinerary condition gives

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If $q_B<2^L$, then

```math
q_B=r_2(s).
```

A sufficient condition is $L>2B$, since $0<r<2^B$ implies $q_B<2^{2B}$ after
$B$ accelerated steps.

**Role.**  Removes a major fake-continuum degree of freedom: for a long suffix,
the suffix fixes the integer quotient entrance exactly.

**Status.**  Algebraically clear and strongly supported by B=24/B=25 probes:
same-suffix groups have no multiple $q_B$ values.

**Proof Route.**  Finite parity-cylinder residue theorem for the suffix plus
the crude growth bound $q_B<2^{2B}$.

**Debt.**

- Write the formal finite-word residue $r_2(s)$ definition.
- Tighten or replace the crude $2^{2B}$ growth bound if needed.
- State growth condition $n-C-B>2B$ or its optimized version.

### Lemma 4: Affine Suffix Identity

**Statement.**  On a zero-address integer-itinerary suffix,

```math
X_{B+t}=P_tX_B+H_t,
\qquad
P_t=\frac{3^{S_t}}{2^t}.
```

The integer quotient orbit satisfies

```math
q_{B+t}=P_tq_B+H_t,
```

and therefore the older amplitude form is

```math
X_{B+t}=q_{B+t}+P_t(X_B-q_B).
```

**Role.**  Supplies the one-dimensional suffix lower-hull problem in entrance
coordinate $X_B$.

**Status.**  Exact and implemented in probe tooling.

**Proof Route.**  Induct over the accelerated branches on the suffix.

**Debt.**

- Promote from working log/tool identity to a formal lemma with consistent
  indexing.

### Lemma 5: Shifted-Hull Step 4 Lemma

**Statement.**  There exist fixed constants $f,M,\eta>0$ such that every
dangerous forced suffix $s$ satisfies

```math
\inf_{X\in I_s(f,M)}\mu_s(X;f)\ge\eta.
```

Current evidence supports the conservative template

```math
f=0.15,\qquad M=0.25,\qquad \eta\approx1.
```

The bound remains positive under stress probes such as $M=0.50$ and
$f=0.13$ on row `(233,147)`.

**Role.**  This is the current Step 4 crux.  It gives fixed-size centered
AB-envelope damage directly.

**Status.**  Strong empirical and structural evidence.  Not proved
asymptotically.

**Proof Route.**

For each suffix, $\mu_s(X;f)$ is a maximum of affine functions.  Its infimum
over the interval $I_s(f,M)$ occurs at an endpoint or at a crossing of two
shifted lines.  Thus the lemma is a finite convex-envelope statement over the
dangerous forced-suffix class.

The current probe `tools/probe_step4_shifted_margin.py` certifies this
exactly on the tested records.  Dominant witnesses concentrate at a small set
of AB ridge / shifted-hull coordinates, e.g. B=25 witness counts:

```text
197:8, 132:7, 134:3, 194:2, 151:2, 178:2
```

**Debt.**

- Identify the theorem-level dangerous suffix class.  Low sigma plus high
  floor is a good empirical classifier but may not be the final hypothesis.
- Prove a uniform lower bound for the shifted convex envelope over that class.
- Explain structurally why the witness set is forced to include high AB-ridge
  shifted-hull coordinates.
- Handle finite-row/front exceptions.

### Lemma 6: Shifted Margin Implies Centered Damage

**Statement.**  If $m(w)\ge f m_A$, $X_B\in I_s(f,M)$, and
$\mu_s(X_B;f)\ge\eta$, then

```math
G_A^-(w)\ge\eta.
```

**Role.**  Closes Step 4 once Lemma 5 is proved.

**Status.**  Algebraically immediate.

**Proof.**  For every $j\in J$,

```math
\frac{h_w(j)}{m_A}
=
\frac{Y_j(X_B)-m(w)}{m_A}
\le
\frac{Y_j(X_B)}{m_A}-f.
```

Thus

```math
\frac{h_A(j)-h_w(j)}{m_A}
\ge
f+\frac{h_A(j)}{m_A}-\frac{Y_j(X_B)}{m_A}.
```

Maximizing over $j\in J$ gives $G_A^-(w)\ge\mu_s(X_B;f)$.

**Debt.**  None beyond aligning notation in the final proof.

### Lemma 7: Contradiction To AB Stability

**Statement.**  For large enough rows,

```math
\eta>C_{\text{AB}}/n.
```

Therefore Lemmas 1 and 6 are incompatible for a surviving cycle candidate.

**Role.**  Produces the cycle admissibility contradiction.

**Status.**  Formal once constants and finite-front threshold are fixed.

**Debt.**

- Determine explicit threshold $n_0$ from $\eta$ and $C_{\text{AB}}$.
- Pair with finite verification or existing finite cycle-length bounds.

## Current Best Proof Chain

Assume a large surviving integer cycle candidate.

1. Lemma 1 puts it in the AB-centered stability cell with
   $m(w)\ge f m_A$ and $G_A^-(w)\le C_{\text{AB}}/n$.
2. Lemma 2 supplies a long zero-address suffix.
3. Lemma 3 fixes $q_B$ from the suffix, removing fake continuum quotient
   freedom.
4. Lemma 4 gives $X_{B+t}=P_tX_B+H_t$.
5. The suffix minimum condition places $X_B\in I_s(f,M)$.
6. Lemma 5 gives $\mu_s(X_B;f)\ge\eta$.
7. Lemma 6 gives $G_A^-(w)\ge\eta$.
8. Lemma 7 contradicts $G_A^-(w)\le C_{\text{AB}}/n$.

## Status Summary

| Lemma | Status | Main Debt |
|---|---|---|
| 1. Cycle-to-dangerous-cell | partial | import AB-centered stability in exact coordinates |
| 2. Low-entry suffix | partial | connect cycle criterion to low-entry/supplied suffix |
| 3. Suffix fixes $q_B$ | strong | formalize residue and growth condition |
| 4. Affine suffix identity | essentially done | promote to proof text |
| 5. Shifted-hull Step 4 | strong candidate | prove uniform convex-envelope lower bound |
| 6. Margin implies damage | done | notation cleanup |
| 7. AB contradiction | straightforward | constants and finite-front threshold |

## Recommended Next Work

1. Formalize Lemmas 3, 4, and 6 first.  They are clean and should become
   stable proof text quickly.
2. Convert Lemma 5 from probes to a theorem program:
   characterize the dangerous forced-suffix class and prove
   $\inf\mu_s\ge\eta$.
3. In parallel, write the AB-centered stability import as Lemma 1 with exact
   dependencies and constants.
4. Keep the old ridge/tau and two-band split tools as diagnostics only.  The
   shifted margin is the current proof-facing object.
