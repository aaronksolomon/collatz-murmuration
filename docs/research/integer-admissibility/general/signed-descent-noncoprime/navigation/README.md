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

- [`signed-descent-noncoprime-work.md`](../work/signed-descent-noncoprime-work.md)
  — append-only theory, audit, and computation ledger.
- [`signed-descent-noncoprime-results.md`](../results/signed-descent-noncoprime-results.md)
  — standalone proved `SDN-R1`--`SDN-R8` theorem layer, including the
  full-sheet ladder `SDN-R3a`, unconditional pure-seam exclusion and seam
  budget `SDN-R3b`--`SDN-R3c`, reduced-ray and arbitrary-seam rigidity
  `SDN-R7a`--`SDN-R7i`, including exact ground contact, comparable-rung
  carries, no-wrap higher-rung closure, and the two-bottom ground
  localization, sorted-layer braid rank
  `SDN-R5a`, and the all-row positive descent floor `SDN-R8`.
- [`signed-descent-noncoprime-emp-results.md`](../results/signed-descent-noncoprime-emp-results.md)
  — reviewed exhaustive finite calibration with exact domains and artifacts.
- [`signed-descent-noncoprime-directions.md`](../directions/signed-descent-noncoprime-directions.md)
  — current workspace-local forward synthesis and proof debts.
- [`signed-descent-noncoprime-proof-audit.md`](../archive/audits/signed-descent-noncoprime-proof-audit.md)
  — claim disposition, dependency, notation, and scope audit for the opening
  theory round.
- [`signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md`](../archive/audits/signed-descent-noncoprime-seam-loss-proof-audit-2026-08-02.md)
  — complete round audit for `SDN-R3b`--`SDN-R3c` and
  `SDN-R7c`--`SDN-R7i`, including seam loss, ground contact, comparable
  carries, bottom-gap cofactor exclusion, no-wrap closure, and the
  two-bottom ground audit.
- [`../signed-descent-polygon/packet-09-assessment-proof-audit-2026-08-02.md`](../../../descent-completion/signed-descent-polygon/archive/audits/packet-09-assessment-proof-audit-2026-08-02.md)
  — governing audit for the full-sheet loss ladder, seam gate, reduced-ray
  invariance, and concatenated-block low-rung scope.
- [`sources.md`](../references/sources.md)
  — authoritative bibliography and exact claim-locator register for the
  external imports used by `SDN-R7a`, `SDN-R7c`, `SDN-R7f`, and `SDN-R8`.
- [`../signed-descent-polygon/`](../../../descent-completion/signed-descent-polygon/navigation/README.md)
  — governing coprime SDP source, including the live SDP-R18j--SDP-R18l
  ground-residue, carry-corridor, and support/no-wrap results.
- [`../order-apery-carry/`](../../../descent-completion/order-apery-carry/navigation/README.md)
  — active all-row successor synthesis importing this workspace as its
  sheet theorem source without moving or renaming SDN results.
- [`../resonant-transfer/`](../../resonant-transfer/navigation/README.md)
  — all-row twisted-sheet ring, split boundary, sheet cofactor, and legal
  lifted-cylinder interfaces.

## Main Boundary

The formal noncoprime transport is no longer open: the semimodule, gap-poset,
rank, filter-path, descent-character, positive loss ladder, and toric
structures all have exact sheeted versions. Every full-zero sheet profile
lies on the same quotient ladder as its reduced ray, and a neutral child is
exactly a contained lower rung. If a reduced target already decodes, its full
cofactor lift is only the repeated reduced word. What remains is an
existence/rigidity theorem for the sharply reduced survivors: an
interior-first ground atom, a no-wrap rung-one atom, or a wrapped higher atom
that is carry-open or must be excluded directly under the carry lock.

The former arbitrary-seam oscillation scope gap is now closed at the loss
level. SDN-R7c clears the maximum seam height into an integral cofactor
vector and proves

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{55}{96}3^u
```

for every nonrepeated cofactor-admissible profile. Thus a least-period rung
$j$ satisfies
$(j+1)(2^{\varepsilon_{n,u}}-1)>55/384$, and the ground rung requires
$\varepsilon_{n,u}>\log_2(439/384)$. SDN-R7d additionally identifies seam
height with the exact binary valuation lost at a formal reduced-prefix
boundary. These statements localize every survivor but do not yet construct
a lower neutral filter.

SDN-R7e gives every rung exact cofactor content, pins its first phase by the
primitive reduced ground residue, and forces every least-period ground
survivor into the interior of the first reduced sheet. Candidate
nonemptiness already requires

```math
\frac{z_0}{u_0}<\log_2\!\left(\frac{10}{3}\right)-1<\frac34,
\qquad
\nu_2(G_0^{\mathrm{red}})\le n_0-5
```

on the ground branch. SDN-R7f makes higher-rung descent exactly a sheet-atom
mass question and supplies exact two-ended carry, skip, and carry-lock
conditions for every comparable pair. SDN-R7g excludes the only possible
one-bottom geometries by full cofactor divisibility; hence every decoded
sheet ideal has at least two bottom gaps and no no-wrap rung $j\ge2$ exists.
At equality, the ideal is exactly two disconnected height-one
singleton/domino components, reducing the cofactor gate to two tokens.
SDN-R7h closes that two-bottom ground case completely when $d=2$, so every
least-period two-sheet ground survivor has at least three bottoms. SDN-R7i
places the second component of every remaining two-bottom ground candidate
strictly inside the last sheet; for $d\ge3$ the resulting endpoint-zero,
nonconstant configuration obeys
$\varepsilon_{n,u}>\log_2 3$.

Reduced-core zero modulo $D_0$ is only a necessary gate. Pure seam-only
cancellation is now excluded unconditionally at the full cofactor, but mixed
seam--interior cancellation remains open. The opening exhaustive panel found
many reduced-core zeros and no full-$D$ zero, illustrating the cofactor
separation but proving no unbounded exclusion. The new arbitrary-seam panel
audited $74{,}657$ height-capped legal profiles, found one nonrepeated
cofactor-admissible case saturating the sheet-oscillation floor, and found no
failed exact check; it is likewise bounded calibration only.

External literature enters through the imported Brox, two-logarithm, and
Hercher--Bařina chain used by `SDN-R8` and through the verified-basin clause
of `SDN-R7a`, the basin corollary in `SDN-R7c`, and CC-R11 in the polynomial
contact window `SDN-R7f.12`--`SDN-R7f.13`; `sources.md` records the
attribution boundary. The remaining structural parts of
`SDN-R1`--`SDN-R7i` are repository-proved under their displayed hypotheses.

The broader program was reconciled on 2026-08-03 into
[`Direction 07`](../../../directions/ia-directions-07.md) and the
[`order-apery-carry`](../../../descent-completion/order-apery-carry/navigation/README.md) successor synthesis. This
workspace remains the authoritative sheet theorem source. Packet 09 remains
the pre-ladder state packet, and the manuscript stack is separately governed.
