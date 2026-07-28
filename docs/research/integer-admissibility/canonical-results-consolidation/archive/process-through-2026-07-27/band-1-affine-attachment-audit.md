# IA Independent Results — Band 1 Affine Attachment Audit

Date: 2026-07-24

Status: complete; three independent candidates wholly subsumed by an expanded IA-R1; no new canonical result code required

This audit applies the compactness rule to CC-R1, CC-R3, and CC-R5. A source result does not survive as an independently numbered canonical result when an existing canonical master theorem recovers its complete hypotheses and conclusion. Its historical label remains in provenance and the crosswalk.

## Decision

Expand the scope of IA-R1 from cyclic transfer and obstruction to **affine cyclic transfer and obstruction**. Its physical-phase specialization is

```math
2X_{j+1}-3^{w_j}X_j=w_j.
```

Apply IA-R1 interval contraction with

```math
A_j=2,
\qquad
B_j=3^{w_j},
\qquad
q_j=w_j.
```

For the full interval, the contraction numerator is

```math
\Theta_{[0,n)}(\mathbf w)
=
\sum_{j=0}^{n-1}
w_j2^j3^{w_{j+1}+\cdots+w_{n-1}}
=\rho(w).
```

Cyclic closure therefore gives

```math
DX_0=\rho(w),
\qquad
D=2^n-3^u.
```

These identities recover the three source results completely:

| Source result | Recovery inside expanded IA-R1 | Decision |
|---|---|---|
| CC-R1 | The physical specialization of interval contraction is exactly the affine composition formula for $\rho(w)$. | Wholly subsumed; no independent IA code. |
| CC-R3 | Since $D\ne0$, the full-period equation has the unique rational fixed coordinate $\rho(w)/D$; cyclic re-rooting gives the complete profile, and oddness of $D$ gives odd reduced denominators. | Wholly subsumed; no independent IA code. |
| CC-R5 | Vanishing of the physical obstruction is $D\mid\rho(w)$. Dividing the branch recurrence propagates integrality through every root and forces the prescribed even/odd branch parity. | Wholly subsumed; no independent IA code. |

CC-R2 and CC-R4 remain direct derivation steps: the adjacent-root recurrence is the one-edge physical circuit, and the reduced-denominator formula is elementary reduction of $\rho_j/D$. They require neither independent canonical codes nor a new source-series connector.

## Compact Canonical Shape

The eventual IA-R1 statement should present one dependency-ordered theorem:

1. physical affine composition and full-period contraction;
2. the unique rational cyclic profile;
3. the one-root integer-admissibility criterion;
4. the general cyclic transfer determinant and Smith form; and
5. the temporal-to-sheet obstruction realization.

The clauses may carry equation labels and descriptive headings for readability, but CC-R1, CC-R3, and CC-R5 do not require separate `IA-R1.x` result codes. All three source labels map directly to IA-R1 in provenance.

## Reciprocal-Minimality Decision

No new affine-cycle family is justified. IA-R1 already contains the general interval contraction whose physical specialization produces the scalar numerator, and its cyclic obstruction quotient supplies the divisibility criterion. Keeping a second top-level affine family would duplicate the same cyclic circuit at a less general coordinate level.

The Band 1 independent-candidate count therefore falls from three to zero. Across the full flat queue, 114 candidates remain for the other nine audit passes before further subsumption.
