# Signed Descent Noncoprime

Status: active exact-results and theory workspace

Opened: 2026-08-01

This workspace carries the signed-descent-polygon architecture from coprime
rows to rows with

```math
d:=\gcd(u,z)>1.
```

The correct replacement for the coprime numerical semigroup is a finite
torsion-sheet affine semigroup in
$(\mathbb Z/d\mathbb Z)\times\mathbb Z$. It retains every temporal sheet,
identifies the complete legal cell poset with a finite sheet-gap poset, and
keeps descent rank equal to minimal semimodule generator number. The
full-modulus obstruction is a sheet-valued character in the IA-R1/RT-R2
twisted Knight ring. Its scalar augmentation is a useful rank-$d$ flat core
modulo the reduced determinant $D_0$, but it does not see the geometric
cofactor $S_d$.

The workspace therefore separates three exact layers:

```math
\text{torsion-sheet legal geometry}
\quad+\quad
\text{full-}D\text{ sheet character}
\quad+\quad
\text{reduced rank-}d\text{ flat shadow}.
```

## Documents

- [`signed-descent-noncoprime-work.md`](./signed-descent-noncoprime-work.md)
  — append-only theory, audit, and computation ledger.
- [`signed-descent-noncoprime-results.md`](./signed-descent-noncoprime-results.md)
  — standalone proved `SDN-R1`--`SDN-R8` theorem layer, including the
  sorted-layer braid-rank theorem `SDN-R5a` and the all-row positive descent
  floor `SDN-R8`.
- [`signed-descent-noncoprime-emp-results.md`](./signed-descent-noncoprime-emp-results.md)
  — reviewed exhaustive finite calibration with exact domains and artifacts.
- [`signed-descent-noncoprime-directions.md`](./signed-descent-noncoprime-directions.md)
  — current workspace-local forward synthesis and proof debts.
- [`signed-descent-noncoprime-proof-audit.md`](./signed-descent-noncoprime-proof-audit.md)
  — claim disposition, dependency, notation, and scope audit for the opening
  theory round.
- [`sources.md`](./sources.md)
  — authoritative bibliography and exact claim-locator register for the
  external imports used only by `SDN-R8`.
- [`../signed-descent-polygon/`](../signed-descent-polygon/)
  — governing coprime SDP source, especially SDP-R18--SDP-R18e.
- [`../resonant-transfer/`](../resonant-transfer/)
  — all-row twisted-sheet ring, split boundary, sheet cofactor, and legal
  lifted-cylinder interfaces.

## Main Boundary

The formal noncoprime transport is no longer open: the semimodule, gap-poset,
rank, filter-path, descent-character, and toric structures all have exact
sheeted versions. What remains is an existence/rigidity theorem. A
least-period high-rank full-$D$ zero profile must be shown to contain a
nonempty proper sheet-neutral removable filter, or to reduce by a proper
sheet period or another proved resonant cut.

Reduced-core zero modulo $D_0$ is only a necessary gate. The opening
exhaustive panel found many such zeros and no full-$D$ zero, illustrating the
cofactor separation but proving no unbounded exclusion.

External literature enters only through the imported Brox, two-logarithm, and
Hercher--Bařina chain used by `SDN-R8`; `sources.md` records the complete
attribution boundary. `SDN-R1`--`SDN-R7` remain internally proved.

This workspace does not reconcile the repository-wide IA directions epoch,
state packet, debt matrix, TODO, manuscript, or parent navigation stack.
