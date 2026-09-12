# IA State Delta 13.4 — Provenance

Date: 2026-08-26

Status: mutable provenance companion for the draft
[`post-13.4 theory register`](./ia-state-delta-13.4.md); not a theorem or
external handoff

Current draft checkpoint:

```text
SHA-256 bf7444806b44f9388617b04ffcd47a1f6a24be1f6079659238bc00b51f6b0290
942 lines; 2178 words; 71 unique equation tags; 71 balanced fence pairs
```

## 1. Baseline And Scope

The baseline is live working
[`State Packet 13.4`](./ia-state-packet-13.4.md), retained byte-unchanged at

```text
SHA-256 dee14ce05ff9621cc8148d39ff7913b135e77b2f7837bc886dbf7ecb86bf1b40
3424 lines; 9257 words
```

The delta contains only the new proved theory layer after that checkpoint:

```math
\mathrm{EIS\!-!R31}\text{--}\mathrm{EIS\!-!R34},\qquad
\mathrm{XRS\!-!R20}\text{--}\mathrm{XRS\!-!R24},\qquad
\mathrm{BHC\!-!R1}\text{--}\mathrm{BHC\!-!R13}.
```

It includes compact common definitions and exact nonclaim boundaries needed
to read those statements alone. It excludes computation reports, probe
outcomes, strategic priorities, active debts, work order, and compute design.

## 2. Canonical Sources

- [`EIS-R31`--`EIS-R34`](../endpoint-image-tractability/endpoint-image-results.md)
- [`XRS-R20`--`XRS-R24`](../cross-row-structure/cross-row-structure-results.md)
- [`BHC-R1`--`BHC-R13`](../borel-hall-categorification/borel-hall-results.md)
- [Canonical symbol glossary](../ia-canonical-symbol-glossary.md)
- [Theory result index](../../theory-result-index.md)

The source result files govern theorem status, hypotheses, derivations, and
stable result codes. The delta is a compact comparative register and does not
supersede them.

## 3. Strategy And Computation Separation

Strategy and computation are governed outside the task-neutral state-packet
stack. This provenance file records no active epoch, debt, queue, or compute
authorization; none of that material is imported into the theory register.

Finite post-packet probes remain supporting evidence in their workspace
compute returns and `working_data/` manifests. They are neither summarized
nor promoted by the delta.

## 4. Symbol Reconciliation

The delta uses the persistent BHC notation registered in the canonical
glossary:

```math
B^{\mathrm{aff}},\quad
\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}),\quad
\operatorname{PasRep}_{a,b},\quad
\operatorname{CarObj}_w,\quad
\operatorname{CarRank}_t(w),\quad
\operatorname{PhCar}^{\mathrm{clr}}_t(w).
```

The BHC source's underlying representation letters $L,V$ are deliberately
not imported because canonical IA notation already uses $L$ for a legal
bridge and Section 3 uses $V$ for a suffix word. In the delta only,
$\operatorname{Shift}_{\mathrm{wt}}$ and
$\operatorname{Tensor}_{\mathrm{std}}$ are descriptive section-local tensor
functors for the weight-one character and standard affine-Borel
representation. They are not new persistent symbols.

The added cut layer uses the canonical `XRS-R22`--`XRS-R24` symbols

```math
\operatorname{CanWord}_{u,z},\quad
\mathcal P_{j,r}^{\mathrm{can}},\quad
\mathcal S_{j,r}^{\mathrm{can}},\quad
\alpha_{j,r},\quad\beta_j,\quad
A_{j,r},\quad B_{j,r},\quad
N_{\mathrm{can},D},\quad
\operatorname{CutCorr}_j.
```

The target-row set $\mathcal R_{j,r}^{\zeta}(P)$ is delta-local notation used
only to define $\operatorname{TgtComp}_{\zeta}$ without importing the longer
Direction-14 relation notation. No established symbol is renamed.

## 5. Validation Record

Before use or promotion, verify:

- formula scope against the three canonical result files;
- local definition of every nonstandard symbol;
- unique equation tags and resolved local tag references;
- balanced Markdown/math fences and clean research-math formatting;
- valid local Markdown targets; and
- unchanged Packet-13.4 identity.

The 2026-08-26 checkpoint found no duplicate equation tag, missing local
Markdown target, research-math repair, or diff-whitespace error; all $142$
fences form $71$ balanced pairs, and Packet 13.4 retains its recorded hash.
The delta remains mutable until separately reviewed and accepted.
