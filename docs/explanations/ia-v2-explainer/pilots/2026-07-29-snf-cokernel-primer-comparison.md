# IA V2 §2 Primer Pilot — Comparison

Date: 2026-07-29
Status: reviewed pilot; local candidate accepted and assembled into the explainer

## Scope and independence

The two candidates address the accepted first-primer specification:
integer versus rational solvability, image lattices, unimodular operations,
Smith normal form, invariant factors, determinant and index, cokernels, the
toy index-five model, the physical operator $A_w$, RE-R1, ML-R4–ML-R5, the
carry class, and row $(5,3)$.

The local candidate was drafted before the GPT output was available. GPT-5
received only the separate prompt and self-contained state packet; it did not
receive the local candidate. The raw GPT output has not been shortened,
reformatted, or mathematically corrected.

Candidates:

- [Local candidate](2026-07-29-snf-cokernel-primer-codex.md)
- [Raw GPT-5 candidate](2026-07-29-snf-cokernel-primer-gpt5.md)

## Comparison

| Criterion | Local candidate | Raw GPT-5 candidate |
|---|---:|---:|
| Whitespace word count | 1,928 | 2,765 |
| Requested range | Meets 1,700–2,100 | Exceeds ceiling by 665 words |
| Repository math format | Uses inline and fenced math | Uses bare Unicode and plain-text formulas |
| Section structure | Descriptive headings and continuous argument | Run-in labels; largely one wall of prose |
| Exact identity | $\lambda_w(A_wv)=Dv_0$ | Later states $\lambda_w(A_wv)=0$ |
| Lift independence | Shows $R\mapsto R+2^nz$ and $\kappa\mapsto\kappa+A_wz$ | Asserts independence without the calculation |
| Figure treatment | Marks a planned replacement explicitly | Describes nonexistent panels as though present |
| Overall status | Strong revision base | Raw comparison draft only |

## Mathematical review

The local candidate passed the formula and scope audit. Its toy Smith
reduction, the distinction between determinant and Smith type, the
$x-y\bmod5$ character, the definition of $A_w$, the telescoping identity,
the obstruction and carry relation, and the $(5,3)$ calculation agree with
the canonical results.

The GPT candidate contains one critical exact-versus-modular error. It says
that $\lambda_w$ annihilates the columns of $A_w$ and that
$\lambda_w(A_wv)=0$. The exact identity is

```math
\lambda_w(A_wv)=Dv_0.
```

Only reduction modulo $D$ annihilates the image. The same draft also
conflates the bounded vector $\kappa$ with its class
$\mathfrak c(w)=[\kappa]$ in two places, omits the lift-change calculation,
and refers to an unsupported “product formula for $2\times2$ cyclic blocks”
as a determinant proof.

## Explanatory review

The local version gives the required foundations without adopting a
classroom register. In particular, it explains why rational row operations
such as division by $2$ are not legal integer changes of basis, distinguishes
domain and target basis changes, works the complete toy reduction, and then
transfers only the mechanism—not the toy geometry—to $A_w$. Its carry
passage now recalls parity cylinders, least representatives, and the loss of
one factor of $2$ in the modulus.

The GPT version is encyclopedic rather than shaped as an explanation. It
previews most of the section, repeats rational/integer solvability, repeats
the determinant warning and carry interpretation, then adds both a full
summary and a scope summary. It also leaves terms such as “torsion,”
“character,” “determinant divisors,” and “parity-cylinder residue”
unexplained for the declared reader.

The GPT draft nevertheless contains three concise ideas worth retaining,
after correction:

- state that the Smith invariant factors are unique even though the reduction
  sequence is not;
- explain that the powers of $2$ and $3$ in $\lambda_w$ track phase position
  and later odd branches;
- state explicitly that ML-R4 fixes the cokernel type for every word on row
  $(5,3)$, while the residue $[3]$ excludes only the displayed word.

The independent pilot was preserved through comparison. After the user
accepted it for promotion, these three points were added to the promoted
version in new wording; no other GPT material was retained.

## Figure boundary

The current `figures/fig_snf_steps.png` does not satisfy either draft’s
desired visual explanation. It shows the physical $5\times5$ matrix and its
terminal Smith form, but not the toy image lattice, the index-five
fundamental parallelogram, the five scalar-labeled cosets, or the complete
reduction. Its small footer is also illegible at normal Markdown width.

The local candidate therefore uses an explicit planned-figure callout rather
than claiming that the current asset contains those panels. Rebuilding this
figure is a condition of integration, not part of this drafting pilot.

## Pilot verdict

The local candidate demonstrates the required level and should be the base
if the primer is approved for integration. The raw GPT candidate is useful as
an independent stress test and a source of a few possible sentences, but it
is not insertion-ready. The main explainer remains unchanged.
