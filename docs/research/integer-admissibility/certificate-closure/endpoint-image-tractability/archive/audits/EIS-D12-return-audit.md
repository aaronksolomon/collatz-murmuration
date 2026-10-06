# EIS Direction-12 Theory-Return Audit

Date: 2026-08-19

Status: completed provenance, overlap, proof, scope, and notation audit

Source snapshot:
[`EIS-D12-return-20260819.txt`](./snapshots/EIS-D12-return-20260819.txt),
SHA-256
`0f5949536936147740c5879127f7c4cc4a0f7975a5c49654edb543e3ebfc6627`.

Prompt answered:
[`2026-08-18-EIS-D12-compute-return.md`](./prompts/2026-08-18-EIS-D12-compute-return.md).

## Provenance And Duplicate Check

The received return is new. Its SHA-256 differs from both stored EIS returns,
and its distinctive fixed-modulus assessment did not occur elsewhere in the
repository before intake. The earlier
[`EIS-return-20260818.txt`](./snapshots/EIS-return-20260818.txt) is the
mass/target return already imported as `EIS-R6`--`EIS-R10`; the present return
answers the later Direction-12 compute handoff.

## Disposition Summary

| Return package | Disposition | Canonical home |
|---|---|---|
| Meet/join valuation, simultaneous pass/fail, lobe equality, and CRT intersection identity | Verified and promoted | `EIS-R11` |
| Shape-determined normalized increments, translation-invariant primitive mass, signed capacity, and connected-support lower bound | Verified and promoted after notation and equivalence repairs | `EIS-R12` |
| Canonical-cube target Boolean sublattices, convexity failure, and meet/join pass/fail constructions | Verified and promoted with corrected base-residue choice | `EIS-R13` |
| Rooted affine transfer formula and fixed-modulus equidistribution | Formula verified; spectral argument completed with a uniform primitive-matrix gap and promoted | `EIS-R14` |
| Principal rectangle mass and OAC prefix valuation | Verified only for the ambient principal rectangle, or when that rectangle is contained in the legal ideal; promoted with this scope | `EIS-R15` |
| Neutral-move graph and modulus occupancy profile | Accepted as local Direction-12 organizing objects, not independent theorem claims | EIS Direction 01 |
| CRT-Helly cardinality as the primary route | Demoted: the complex is exactly the divisor-hit function on squarefree full-prime-power products and cannot address prime-$D$ rows | IA Direction 12 and EIS Direction 01 |
| Refinement rewrite-graph sink audit | Accepted as one eligible existing-data computation; not run by this intake | EIS Direction 01 |
| Rooted maximum-multiplicity criterion | Exact corollary promoted in `EIS-R14`; the required full-$D$ pointwise bound remains open | `EIS-R14` and EIS Direction 01 |
| Fixed-modulus nontraction principle | Accepted only as a mechanism-specific strategy boundary assembled from named theorems | IA Direction 12 and EIS Direction 01 |

## Proof Repairs And Scope Controls

1. The return's modulus $Q$ is written $M$ throughout the canonical stack.
   Capital $Q$ is reserved for source and boundary polynomials.
2. The received residue increment $\delta_i$ is not retained. The existing
   endpoint increment $\omega_M(g)=(\alpha-1)\alpha^g$ gives the normalized
   signature without colliding with the canonical defect families.
3. The received $\Theta(B)$ is the existing primitive positive mass. It is
   written $W_{+,\mathrm{prim}}(B)$ and extended linearly to finite signed
   configurations. This avoids the established interval-contraction
   $\Theta$ family.
4. Since the extracted dyadic--ternary prefactor is a unit modulo $M$, modular
   neutrality is equivalent to, not merely implied by, divisibility of
   $W_{+,\mathrm{prim}}$.
5. The connected-support estimate uses grid/Hasse adjacency in the Frobenius
   triangle. A connected $s$-cell support has
   $\Delta a+\Delta b\le s-1$; no assertion is made for a disconnected
   support.
6. In the canonical-cube meet/join-failure construction, the third block
   places the base at target residue minus a chosen nonzero residue. It does
   not place the base at the target itself. This yields two target vertices
   whose meet and join both miss.
7. The affine matrices are the permutation matrices of the canonical branch
   maps $T_0,T_1$, not new $P_0,P_1$ polynomials. Strong connectivity follows
   because the branch permutations generate translation by the unit
   $-1/4$; the zero loop makes the graph primitive.
8. For coefficient extraction, the Perron gap is uniform on the compact
   saddle-radius and phase set. At nonzero phase, the two labeled edges out
   of $-1/2$ coincide and have combined weight $1+r e^{it}$, whose modulus is
   strictly below $1+r$. At zero phase, primitivity gives the strict gap on
   the zero-sum subspace. Uniform matrix-power bounds plus uniform Stirling
   estimates complete the exponential fixed-weight error term.
9. Fixed-modulus mixing is not uniform in a growing modulus. No conclusion is
   drawn for $M=M(n)$, much less $M=D$.
10. In the reverse-product gap poset, the ambient principal upper cone from
    $\Phi(a,b)$ is the full rectangle
    $1\le c\le a$, $1\le d\le b$. A principal upper filter relative to an
    arbitrary legal ideal can be a truncated intersection. `EIS-R15` uses the
    rectangle only when it is contained in the legal ideal.
11. The OAC prefix conclusion additionally requires that the rectangle be the
    removed filter between a supplied pair of comparable decoded full-zero
    rungs. Divisibility of its mass alone does not produce either rung.
12. The exact alias census does not decide whether `EIS-R7.1` generates mass
    equivalence or is confluent. The proposed sink audit remains computation,
    not a theorem.

## Overlap Controls

- `EIS-R12b` extends the established positive-filter primitive mass
  $W_{+,\mathrm{prim}}(F)$ from `SDP-R18f.8` to signed configurations. The
  translated-shape theorem, signed capacity estimate, and connected-support
  bound are the new conclusions; the underlying positive mass is not renamed.
- `EIS-R13` imports the canonical cubes and unit directions from `SZA-R7` and
  the unit subset-sum lemma from `EIS-R4a`. The target Boolean sublattices and
  sharp qualitative failure thresholds are the promoted deductions.
- `EIS-R14a` uses the canonical affine composition and numerator from `IA-R1`
  and the rooted/legal necklace count from `EIS-R1`. The $M$-state coefficient
  formula and fixed-weight spectral estimate are the new endpoint conclusions.
- `EIS-R15.2` is `SDP-R18f.12` divided by $24$; `EIS-R15.4` combines its
  two-adic valuation with `OAC-R18.5`. It is promoted as a scoped
  cross-workspace corollary, not as an independent principal-filter theory.

## Symbol Reconciliation

| Received notation | Canonical disposition |
|---|---|
| $Q$ as a determinant divisor | Replaced by $M$; $Q$ remains reserved for source/boundary polynomials |
| $(p,q)$ as persistent Frobenius coordinates | Replaced by $(a,b)$; $p$ remains the rational-prime symbol |
| $\delta_i$ | Replaced by the existing theorem-local $\omega_M(g_i)$ |
| $\Theta(B)$ and $R(\xi)$ | Replaced by $W_{+,\mathrm{prim}}(B)$ and its signed extension $W_{+,\mathrm{prim}}(\xi)$ |
| $A(\xi),B(\xi)$ | Replaced by $\operatorname{span}_{a-b}(\xi)$ and $\operatorname{span}_b(\xi)$ |
| $R_D(r)$ | Replaced by $N_{\rho,M}^{\mathrm{root}}(r)$; $R_j$ remains a physical cylinder residue |
| $P_0,P_1$ | Replaced by $\mathsf T_0^{(M)},\mathsf T_1^{(M)}$ |
| $\operatorname{Occ}_{u,z}(M)$ | Retained only in the local direction as $N_{u,z}/M$; no global alias added |
| $\mathscr N_Q$ | Replaced locally by $\mathscr N_M$ |

## Direction Disposition

The return recommends a successor epoch, but its verified content sharpens
the same target-anchored mass program activated one day earlier as IA
Direction 12. It changes the operative modulus scale and demotes local CRT
geometry without changing the central target or evidence boundary. The IA
epoch therefore remains Direction 12. Detailed fast-moving strategy is
delegated to the new local
[`EIS Direction 01`](./directions/eis-directions-01.md), while Direction 12,
the root TODO, priorities, and debt pointer receive a compact in-epoch
reconciliation.

No state packet was edited. No computation was launched, and no finite probe
outcome was promoted as an empirical result.
