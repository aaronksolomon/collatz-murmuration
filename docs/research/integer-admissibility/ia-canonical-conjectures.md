# Integer Admissibility Canonical Conjectures

Date: 2026-07-23

Status: active registry of unproved IA claims; not a results file

This file keeps conjectures and other unproved positive claims separate from
[`ia-canonical-results.md`](./ia-canonical-results.md). Labels of the form
`IA-CJ*` are conjecture-registry labels, not result labels. They must not be
entered in the theory-result index, cited as proved imports, or used in a
proof dependency chain.

A result file may link here only to identify an external proof debt. The
authority for every proved premise remains its source results file and, after
review, its exact canonical result statement.

## IA-CJ1 — Positive Top-Layer Peel-Debt Absorption

**Status: Conjectural interface; no proof is known.**

The proved input is the RT-R15 top-layer peel identity. Under the CBR-R4
positive dense repayment, RT-R15 constructs

```math
U_t'=\frac{U_t-\mathbf 1_J(t)}2\in\mathbb Z_{\ge 0}
```

and proves

```math
(\mathcal G_aU')_t=d_t^-+b_t^J,
\qquad
b_t^J
=\mathbf 1_J(t)-2^{a_t}\mathbf 1_J(t+1)
\in\{-2,-1,0,1\}.
```

The open claim is that this bounded signed peel debt can always be excluded
by interval transfer or absorbed in a way that preserves positive integral
repayment.

This formulation records the exact interface stated by RT-R15; it does not
yet specify a universal correction class or a unique absorption mechanism.
Accordingly, IA-CJ1 is not available as a lemma or theorem premise.

**Verified boundary.** RT-R15 proves only the peel identity and the four-value
debt alphabet. RT-R10 supplies sufficient interval-cost exclusions, not a
proof that every remaining debt is absorbable.

**Source:** [RT-R15](./resonant-transfer/resonant-transfer-results.md#16-rt-r15--positive-top-layer-peel).
