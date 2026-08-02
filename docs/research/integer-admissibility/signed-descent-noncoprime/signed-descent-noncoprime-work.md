# Signed Descent Noncoprime Work Ledger

Opened: 2026-08-01

Status: active append-only ledger

## Seed Context

SDP-R18--SDP-R18e put the coprime high-rank problem into an exact numerical-
semigroup language: legal profiles are normalized
$\langle u,z\rangle$-semimodules, descent rank is minimal generator number,
the CTF cell poset is the semigroup gap poset, and every removable filter has
a linear principal-cone path valuation. The construction explicitly stopped
at $d=\gcd(u,z)>1$, where $\langle u,z\rangle\subset\mathbb N$ is not
cofinite and the scalar toric curve loses the difference-of-powers factors.

The repository already had the complementary exact noncoprime algebra:
IA-R1.0 and RT-R2 give the twisted sheet Knight ring and its cyclic full-$D$
quotient; RT-R4 gives the split inner/outer boundary; RT-R6 identifies the
augmentation-zero cofactor $S_d$; and RT-R8--RT-R16 constrain the special
endpoint-zero reduced-block language. This ledger records the push to join
that sheet algebra to the new SDP semimodule and high-rank structures.

## Entry 1: Torsion-Sheet Semimodule Theory Push

**Status: completed 2026-08-01; audited and promoted as SDN-R1--SDN-R3 and
part of SDN-R6--SDN-R7.**

An independent theory-only pass replaced the failed scalar semigroup by the
degree group

```math
G_d=(\mathbb Z/d\mathbb Z)\times\mathbb Z
```

with positive generators
$\boldsymbol p=(-k,u_0)$ and $\boldsymbol q=(c,z_0)$. The relation
$u_0\boldsymbol q-z_0\boldsymbol p=(1,0)$ makes the sheet direction explicit,
while $z\boldsymbol p=u\boldsymbol q$ is the unique toric relation.

The pass derived an ambient union of $u$ rays, a finite sheet-gap set, and the
profile semimodule $\Delta_L^{\mathrm{sh}}$. The identity

```math
\omega_t+\boldsymbol q
=
\omega_{t+1}+g_t\boldsymbol p
```

makes legality exactly semimodule closure. It also found the full gap
coordinates, the $d-1$ pure-sheet resonant gaps, minimal generators, filter
antichains, the principal-cone path valuation, fixed-height modular cell
charges, the sheet-graded toric presentation, and sheet-period reduction.

Codex independently checked the ray normal forms, coordinate ranges, order,
generator criterion, and modular scaling. One integral-ring repair was
required: inverse $Y$-monomials live in the $2$-localization, not the integral
RT ring. The actual dense source and sparse descent boundary remain integral.
The exact dispositions are in the workspace proof audit.

No computation was run by the theory pass.

## Entry 2: Sheet-Valued Descent And Reduction Theory Push

**Status: completed 2026-08-01; audited and promoted as SDN-R4, SDN-R5,
SDN-R7, and scope boundaries.**

A second theory-only pass worked directly in the IA-R1/RT-R2 twisted ring.
It found a termwise sheet descent recurrence and hence a sparse positive-gap
boundary equal to

```math
(S^cY^{z_0}-1)\mathcal V_L^{[H]}.
```

The identity $2(S^cY^{z_0}-1)=h+1$ makes this boundary equivalent to the
original dense representative in the full cokernel. This is the exact
noncoprime analogue of SDP-R3 and does not stop at the reduced determinant.

The same pass separated the obstruction into an aggregate primitive-row
relation modulo $D_0$ followed by one augmentation-zero class modulo $S_d$.
It showed why full zero does not imply individual reduced-block zero, why an
arbitrary legal profile need not admit endpoint-zero reduced-block cuts, and
why a proper sheet period is the exact proper-power reduction. It also
identified the determinant cofactor with the homogeneous cyclotomic factors
at the Collatz gauge.

The proposed scalar Laurent character used negative $Y$ powers. The promoted
SDN-R4 statement was reconstructed with the integral dense RT basis, while
SDN-R5 keeps its scalar polynomial in an independent formal variable. The
positive-$D$ scope of the full modular equivalence was retained.

No computation was run by the theory pass.

## Entry 3: Braided Flat-Core And Toric Theory Push

**Status: completed 2026-08-01; exact core, sorted-layer, braid-rank, and
toric claims promoted in SDN-R5--SDN-R6.**

A third theory-only pass sorted the $d$ temporal sheet heights at every
reduced phase. Order statistics preserve the legal one-step inequality, so
the sorted profiles form $d$ legal layers on the reduced coprime clock. Their
translated coprime flat cores sum to the scalar rank-$d$ core. The unsorted
phase matching is a permutation braid with cyclic sheet monodromy; this is
the information discarded by scalar augmentation.

The pass also gave the sheet-graded toric cover and a resonant-cut picture.
The toric norm and presentation were independently checked and promoted.
The proposed convex matching inequality for layer ranks was separately
reconstructed by Monge uncrossing and promoted as SDN-R5a. A possible
induction on repeated descent exponents remains a workspace direction because
obstruction inheritance across a resonant cut is not proved.

No computation was run by the theory pass.

## Entry 4: Opening Claims Integrated

**Status: completed 2026-08-01 as SDN-R1--SDN-R7.**

The three returns converge rather than compete. The torsion-sheet semimodule
is the faithful all-row object; the rank-$d$ flat core is its scalar
augmentation; and the sorted semimodule flag is a useful coprime-coordinate
view whose missing braid is precisely sheet information.

The promoted exact chain is:

1. legal profiles $\leftrightarrow$ intermediate torsion-sheet semimodules;
2. legal cells $\leftrightarrow$ finite sheet gaps, including a resonant
   pure-sheet antichain;
3. descent rank $=$ minimal generator number at every gcd;
4. filters $\leftrightarrow$ upper sheet-gap filters with linear cone paths;
5. full-$D$ neutrality $=$ zero sheet-character path;
6. dense character $\leftrightarrow$ sparse positive-gap sheet boundary;
7. scalar augmentation $=$ rank-$d$ flat core modulo $D_0$;
8. sheet-graded toric determinant $=$ the full difference of powers; and
9. sheet translation invariance $=$ proper-period reduction.

The formal transport debt is closed. The surviving high-rank debt is to
produce a nonempty proper full-$D$ neutral sheet path, or an exact reduction,
from the positive cycle-facing hypotheses. No repository-wide strategy
documents were reconciled.

## Entry 5: Exact Reduced-Versus-Full Sheeted-Core Panel

**Status: completed 2026-08-01 as SDN-E1; no theorem depends on the panel.**

The exact streaming probe `tools/probe_sdn_sheet_core.py` was added with five
focused tests in `tests/test_probe_sdn_sheet_core.py`. Detached session
`sdn-sheet-core-20260801` ran the launcher
[`run_sheet_core_panel_20260801.zsh`](../../../../working_data/signed_descent_noncoprime/run_sheet_core_panel_20260801.zsh)
and completed normally, leaving no live screen socket.

The panel exhausts $72{,}674$ endpoint-zero legal bridges on six declared
positive noncoprime rows with height caps two or three. It checks the exact
sheet-core division, coefficient bound, repeated-block/outer-boundary
equivalence, and the implication from full to reduced zero. There were no
identity failures.

There were $2{,}665$ reduced-core zeros modulo $D_0$, all heterogeneous, but
no full-$D$ zero. This is strong bounded evidence that scalar augmentation is
far weaker than the full sheet cofactor; it is not an unbounded exclusion and
does not choose the next proof route. Exact rows, commands, hashes, logs, and
raw records are in
[`sheet_core_panel_20260801_summary.md`](../../../../working_data/signed_descent_noncoprime/sheet_core_panel_20260801_summary.md)
and the workspace empirical-results file.

## Entry 6: High-Rank Transfer Completed

**Status: completed 2026-08-01 as SDN-R5a and SDN-R8.**

Two high-rank consequences were audited after the structural integration.

First, sorting the sheet heights cannot reduce total positive-gap support.
At each reduced phase, the sorted matching minimizes the convex excess
$\sum(g-1)_+$ among legal sheet matchings. Since total gap mass is fixed,
this maximizes support and gives the exact braid defect

```math
\sum_q\delta_q-\delta(L)
=
\kappa(L)-\sum_q\kappa_q
\ge0.
```

Thus some primitive layer has rank at least
$\lceil\delta(L)/d\rceil$, while every layer has the near-maximal floor
$\delta_q\ge z_0-\kappa(L)$. This is a geometric rank transfer only; it does
not make an individual layer obstruction zero.

Second, the proof of SDP-R8's $\delta\ge41$ positive descent floor was
re-audited for its gcd use. A least-period parity word has a primitive gap
word, while NDC-R10.8, CC-R11, and IA-R9.0 are all row-uniform. The numerical
argument therefore proves the same floor for noncoprime least-period positive
cycles. This is promoted as SDN-R8 with the complete Brox, Rhin,
Simons--de Weger, Hercher, and Bařina source chain in the folder-local
`sources.md`.

Together, SDN-R8 puts every positive gcd branch into the same absolute
high-rank regime, and SDN-R5a describes exactly how that rank can distribute
among primitive sorted layers. The unresolved step remains full-$D$ neutral
filter existence or an obstruction-preserving reduction.

## Entry 7: Final Scope And Terminology Audit

**Status: completed 2026-08-01; no mathematical claim changed.**

A final independent theory-only audit rechecked SDN-R5a's Monge uncrossing
and SDN-R8's imported arithmetic chain. Both were confirmed. Three scope and
terminology points were repaired in the promoted documents: SDN-R8 now
explicitly drops the workspace-wide $d>1$ assumption so its all-row title is
literal; the consequences qualify full sheet-character equivalences by the
proved $D>0$ RT scope; and sorted components are described as legal layers on
the coprime reduced row, avoiding any implication that their words are
least-period primitive.

The earlier phrase “primitive sorted layers” in Entry 6 is historical
shorthand for “layers on the primitive/coprime reduced clock”; it does not
assert word primitivity. No computation was run in this audit.

## Entry 8: Probe-Domain Wording Audit

**Status: completed 2026-08-01; raw data and counts unchanged.**

The probe generator was re-read against the empirical boundary. It fixes only
the global normalization $L_0=L_u=0$ and permits arbitrary heights at every
internal reduced-clock seam $L_{ju_0}$. The empirical-results file and durable
run summary now state this explicitly. Thus the panel exhausts the full
height-capped SDN-R1 legal domain on its six rows, not merely the stronger
endpoint-zero reduced-block subdomain. It remains bounded in row and height.

## Entry 9: Primary-Source Metadata Check

**Status: completed 2026-08-01; attribution spelling repaired.**

The folder-local source records were checked against the primary journal
pages/full texts for Brox and Hercher and the published records for the
Simons--de Weger and Bařina imports. The Hercher author's given name was
corrected from “Christoph” to “Christian.” The cited theorem chain, locators,
and numerical thresholds were otherwise unchanged.
