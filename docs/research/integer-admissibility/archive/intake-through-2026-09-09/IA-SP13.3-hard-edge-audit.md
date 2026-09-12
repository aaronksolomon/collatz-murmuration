# IA SP13.3 Hard-Edge Return Audit

Date: 2026-08-23

Status: completed claim, hypothesis, notation, and routing audit; repaired
theorems promoted to EIS and XRS; strategy and computation consequences
reconciled in IA Direction 12 and `IA12-CDIR-02`; no computation authorized
or launched

Source prompt:
[`2026-08-22-IA-SP13.3-hard-edge.md`](./prompts/2026-08-22-IA-SP13.3-hard-edge.md)

Verbatim return:
[`IA-SP13.3-hard-edge-return-20260823.txt`](./snapshots/IA-SP13.3-hard-edge-return-20260823.txt)

## 1. Supplied Bundle And State Boundary

The external theory pass received the hard-edge prompt together with frozen
Packet 13.3, IA Direction 12, the final `IA12-CDIR-01` Phase-04 compute
return, and the active successor `IA12-CDIR-02`. The repository identities at
intake were:

| Artifact | SHA-256 |
|---|---|
| [Hard-edge prompt](./prompts/2026-08-22-IA-SP13.3-hard-edge.md) | `a35af4bcd0c8c97d78732fd80b75a796141e130d5b8124d3dcda7cbc771b38d3` |
| [Frozen Packet 13.3](./state-packets/ia-state-packet-13.3.md) | `31af5189096c09b3de6f30c21f404c4cd75ddea3ef52db871b4a6d34b8e58710` |
| [IA Direction 12](./directions/ia-directions-12.md) | `c5cf9c6c789baedee0f5e0d30e7c3acfda0b798092d2df9c5de5d35e34139ab3` |
| [Phase-04 compute return](./endpoint-image-tractability/compute-returns/2026-08-22-EIS-anchor-01.md) | `85fd4926b75105e9064de1165fc8b4f22fb4b61030c810db0501fb938a79ac44` |
| [`IA12-CDIR-02`](./compute-directions/IA12-CDIR-02.md) | `c439fee907d1e44a881f11522308b39d1abfc6bc07fae3f49e3657f755858d06` |
| [Verbatim return](./snapshots/IA-SP13.3-hard-edge-return-20260823.txt) | `79dcaf32cbce926e30ce02532df8f9a849a97600a2d241217f82c3cac1bb1c08` |

Packet 13.4 is the live working packet receiving the verified delta. It has
not been frozen, promoted as a handoff, or supplied to an external agent.

## 2. Claim Disposition

| Received package | Audit disposition | Destination |
|---|---|---|
| Universal rational carry and determinant kernel | Proved after replacing the conflicting received $\mathcal K_{n,u}$ by $\operatorname{CarKer}_{n,u}$ | `EIS-R26` |
| Carry-coset denominator and target cofactor | Proved; promotes $\operatorname{Cof}_D$ from a Direction-12-local diagnostic to a canonical endpoint coordinate | `EIS-R26` and symbol glossary |
| Pair-difference torsor blindness | Proved for the pair-carry data alone; it is a nonidentifiability statement up to common translation, not a claim that the underlying words or residues are unknowable when separately retained | `EIS-R27a` |
| Reverse-jet/centered-core degree duality | Proved when the first reverse difference satisfies $d\le n-2$; the zero-polynomial endpoint case requires a separate convention and is not silently included | `EIS-R27b` |
| Orbit-resolved positive carry and cyclic arc system | Proved after replacing the received coefficient $\delta_t$, which conflicts with the canonical defect family, by $c_t^{\mathrm{orb}}$ | `EIS-R28` |
| Rerooting carry class | Proved over $\mathbb Q[X]/(\operatorname{Det}_{n,u})$ for an arbitrary fiber; it lies in the integral quotient on the zero fiber | `EIS-R28b` |
| Exact denominator of every nonempty arc carry | Proved from root-invariance of $\gcd(D,\rho)$ and the constant coefficient of the arc polynomial | `EIS-R28c` |
| Ternary suffix code and same-fiber valuation | Proved after replacing reserved $\Theta_m$ by $\operatorname{Ter}_m$ and allowing depth $m=0$ | `EIS-R29a` |
| Same-fiber dyadic quotient genealogy | The unconditional statement is $\min\{\nu_2(q_{ij}),k\}=\operatorname{lcp}(p_i,p_j)$; the uncapped equality requires $p_i\ne p_j$, which holds for distinct zero targets by `EIS-R22a` | `EIS-R29a` |
| Uncapped zero-fiber ternary genealogy and pair budget | Proved under the displayed state-ceiling inequality | `EIS-R29b` |
| Triple topology | Repaired: each valuation array is ultrametric, but the joint taxonomy also contains tied and one-sided cases in addition to aligned and transverse exceptional pairs | `EIS-R29c` |
| No ternary longest-common-suffix or jet-only rule | Proved; the explicit shifted-one-block family gives arbitrarily deep ternary coincidence with immediate reverse-jet separation | `EIS-R29d` |
| Exact boundary-height block composition | Proved for contiguous temporal mechanical blocks with the absolute cut and endpoint heights retained | `XRS-R19` |
| General Farey gate opening | Conditional only: `XRS-R19` opens a phase precisely when the proposed Farey decomposition is audited as such a temporal concatenation; a genuinely two-dimensional seam may require more state | `IA12-CDIR-02`, Phase 03 |
| Signed canonical-Frobenius polynomial obstruction | Proved as exact integer-lattice membership; zero class is only the signed layer and does not imply positivity, $0/1$ support, filter closure, containment, or decoding | `EIS-R30` |
| Integral cyclic carry sheaf trichotomy | Open research architecture, not a theorem | EIS work ledger and IA Direction 12 |

## 3. Exact Algebra Checks

The repaired carry decomposition is

```math
\operatorname{Car}^{\mathbb Q}_w
=\operatorname{NumDD}_w
+\frac{\rho(w)}D\operatorname{CarKer}_{n,u},
\tag{IA-HEA.1}
```

where the second summand has leading coefficient $\rho(w)/D$. Therefore the
least common coefficient denominator is exactly

```math
\operatorname{den}(\operatorname{Car}^{\mathbb Q}_w)
=\frac D{\gcd(D,\rho(w))}.
\tag{IA-HEA.2}
```

Within one residue fiber, subtraction cancels the common fractional coset.
For an oriented pair with quotient $q>0$,

```math
C_\Delta^\circ
:=C_\Delta-q\operatorname{CarKer}_{n,u}
=\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}.
\tag{IA-HEA.3}
```

If $d$ is the first differing reverse coefficient and $d\le n-2$, reciprocal
duality gives

```math
\deg C_\Delta^\circ=n-2-d,
\qquad
C_\Delta^\circ(0)=\frac{w_0^+-w_0^--qD}{2}<0.
\tag{IA-HEA.4}
```

Thus reverse-jet depth and centered-core degree are the same pair-difference
datum. The finite Phase-04 finding of shallow jets and row-scale raw cores is
not promoted as an empirical result; its durable role is compute support for
the algebraic audit and a warning against counting those coordinates twice.

## 4. Symbol Reconciliation

| Received symbol | Canonical or promoted symbol | Reason |
|---|---|---|
| $\mathcal K_{n,u}$ | $\operatorname{CarKer}_{n,u}$ | $\mathcal K$ conflicts with the arithmetic quotient and decoded-rung families |
| $\mathcal J_w$ | $\operatorname{NumDD}_w$ | descriptive divided-difference operator; avoids a new persistent scripted base |
| $\delta_t$ | $c_t^{\mathrm{orb}}$ | $\delta$ is reserved for canonical defect data |
| $\Gamma_w$ | $\Xi_w^{\mathrm{car}}$ | typed ambient carry current; avoids the semigroup $\Gamma_{u,z}$ family |
| $H_A$ | $\operatorname{ArcCar}_w(t,\ell;X)$ | descriptive cyclic arc carry |
| $\Theta_m(s)$ | $\operatorname{Ter}_m(s)$ | $\Theta$ is reserved for interval contraction |
| $\tau_U(s,t)$ | $\operatorname{tdepth}_U(s,t)$ | distinguishes ternary coincidence depth from established threshold and lift variables |
| $\mathcal R_B,\mathcal D_B$ | $\operatorname{AttNum}_B,\operatorname{AttDef}_B$ | avoids the physical-residue and generic defect bases |
| $\Psi_{u,z}$ | $\operatorname{Pas}^{\mathrm{leg}}_{u,z}$ | exact restriction of the established ambient Pascal map |
| $V^{\mathrm{leg}}_{u,z}$ | $\operatorname{Span}^{\mathrm{leg}}_{u,z}$ | descriptive signed integer image |

## 5. Computation And Strategy Boundary

The promoted algebra changes which `IA12-CDIR-02` phases are mathematically
typed; it does not authorize a run.

- Phase 01 must quotient out the universal carry kernel and the forced
  jet/degree identity before measuring conditional information.
- Phase 02 has an exact nonzero-fiber control statistic, but the main
  same-necklace zero phase remains blocked.
- Phase 03 is typable only for an audited contiguous temporal-block
  decomposition.
- Phase 04 has an exact signed-lattice layer; its positive, incidence, and
  one-sided-filter layers remain gated.
- Phase 05 remains blocked on an actual positive one-sided legal producer.

No preregistration, implementation, probe, result promotion from finite data,
or process launch follows from this audit.
