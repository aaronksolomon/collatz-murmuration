# Borel–Hall Categorification Work Ledger

Date opened: 2026-08-23

Status: active append-only theory ledger

## Seed Context

This workspace asks whether the established cyclic extension/carry system
and rational-Catalan legal space admit a categorical interface that retains
information erased by the ambient Pascal character. It is governed by
[`BHC Direction 01`](./directions/bhc-directions-01.md) under IA Direction 12.

## Entry 1 — Langlands-Inspired Return Audited And Workspace Opened

**Date:** 2026-08-23

**Status:** completed theory-return audit; `BHC-R1`--`BHC-R4` promoted; no
computation authorized or launched

The GPT return is preserved byte-exactly at
[`BHC-return-20260823.txt`](./snapshots/BHC-return-20260823.txt), with
SHA-256
`e2b63c2bf8ddfbd4342b9fbcbd2bab088a4972198cc60f81b84a20d073f1c4dc`.
Its complete claim disposition is
[`BHC-return-audit.md`](./BHC-return-audit.md).

The return identified a real categorical lift but overstated several typing
points. The branch matrices are not invertible over $\mathbb Z$, so the
standard local-system formulation uses $A=\mathbb Z[1/6]$; because
$\gcd(D,6)=1$, the obstruction remains $A/DA\cong\mathbb Z/D\mathbb Z$ and
the splitting fiber is unchanged. The displayed Borel exact sequence also
requires the normalized affine subgroup $B^{\mathrm{aff}}$, not an
unqualified full Borel with two diagonal characters.

Within that repair, the ambient Pascal presentation is exactly the
Grothendieck character of nonnegative-weight $B^{\mathrm{aff}}$
representations. On the zero fiber the positive carry current lifts to

```math
\operatorname{CarObj}_w
=\bigoplus_t\operatorname{PasRep}_{a_t,b_t}^{\oplus c_t^{\mathrm{orb}}},
\qquad
\operatorname{ch}[\operatorname{CarObj}_w]
=\operatorname{Car}_{w,\rho(w)/D}.
```

Separately, `SDP-R18` and the Piontkowski/Gorsky–Mazin cell decomposition
give a precise common index set: normalized $\langle u,z\rangle$
semimodules label both legal profiles and Jacobi-factor cells. This is an
index crosswalk only. Closure order, Hasse correspondences, endpoint mass,
rerooting, and carry sheaves have not been geometrized.

The accepted research route is therefore to test a support-preserving
categorical lift before any Langlands claim: audit the legal subcategory,
construct functorial rerooting/arc data, define a valid relative obstruction,
and only then test Hall/Hecke propagation. The strongest early falsifier is
failure of legal cell incidence to support any correspondence compatible
with splitting and rerooting.

The route is recorded as `IA-12/D11` and as a gated extension of
`IA12-CDIR-02` Phase 04. Packet 13.4 was not edited.

---

## Entry 2 — BHC Compute Sequence Established

**Date:** 2026-08-23

**Status:** compute-program companion created at user request; all phases
theory-gated; no preregistration or run authorized

[`BHC01-CDIR-01`](./compute-directions/BHC01-CDIR-01.md) preserves the
return's bounded tests as a sequential falsification program: legal
closure leakage, legal-Hasse/geometric incidence compatibility, categorical
rerooting beyond $K_0$, a valid relative obstruction, and only then
Hall/Hecke split propagation.

The companion separates shared semimodule labels from geometric incidence,
Pascal-graph reachability from exact/Serre/thick closure, and character
equality from categorical equivalence. Every phase preserves its first
boundary, incidence, transport, quotient, or propagation witness. Phases
01--02 remain blocked on exact legal-generator and geometric-incidence
definitions; Phases 03--05 have stronger upstream gates. No BHC computation
is presently preregistered or active.

---

## Entry 3 — Affine-Quiver Model And Serre Leakage Proved

**Date:** 2026-08-24

**Status:** analytic theorem round completed; `BHC-R5`--`BHC-R7` proved and
promoted; no computation or strategy reconciliation

The nonnegative-weight representation category of
$B^{\mathrm{aff}}=\mathbb G_a\rtimes\mathbb G_m$ is exactly the finite-
support representation category of the oriented quiver
$0\to1\to2\to\cdots$. The grading records the $\mathbb G_m$ weights and the
degree-$1$ arrow is the infinitesimal $\mathbb G_a$ action. Standard symmetric-
power decomposition then gives an explicit interval barcode for every
$\operatorname{PasRep}_{a,b}$.

Consequently the idempotent-complete additive legal category is now exact
and finite: it consists of the interval summands displayed in `BHC-R6.2`.
The Serre branch closes negatively. With
$k_{\mathrm{leg}}=2+\lfloor u/z\rfloor$,

```math
\operatorname{Serre}
(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
=\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}}),
```

and already imports the simple $L^{\otimes k_{\mathrm{leg}}}$ outside the
additive legal closure. Thus Serre closure remembers only the complete weight
band, not the Catalan legal family. The extension-closed and derived/thick
branches remain open but are now finite quiver problems; geometric incidence,
rerooting, and Hall/Hecke gates are unchanged.

Moreover, the raw positive carry object has nonzero weight zero, so it lies
outside the legal Serre band and therefore outside every additive,
extension-closed, or derived thick lift generated by these legal objects.
This obstruction already factors through character. Any surviving BHC source
must therefore be a new relative or boundary object, not
$\operatorname{CarObj}_w$ itself.

No BHC probe was run or preregistered. BHC Direction 01, its compute
companion, IA Direction 12, and State Packet 13.4 were not reconciled in this
entry.

---

## Entry 4 — Hall Wedge And Derived Collapse Promoted

**Date:** 2026-08-24

**Status:** completed theory-return integration; `BHC-R8`--`BHC-R10`
promoted; strategy reconciliation pending; no computation authorized

The cross-workspace theory return is preserved at
[`IA-post-returns-theory-20260824.txt`](../snapshots/IA-post-returns-theory-20260824.txt)
and audited in
[`IA-post-returns-theory-audit.md`](../IA-post-returns-theory-audit.md).

The intermediate closure left open in Entry 3 is now exact. With
$k_{\mathrm{leg}}=2+\lfloor u/z\rfloor$, the extension/Karoubi closure is
the interval Hall wedge

```math
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,
\qquad
\ell_-+\ell_+\ge u+k_{\mathrm{leg}}+1,
\qquad
(\ell_-,\ell_+)\ne(n-1,n-1).
```

Off $(u,z)=(3,2)$, the ordinary thick closure is the full legal support-band
derived category, and its relative quotient retains only weights
$0,\ldots,k_{\mathrm{leg}}-1$. In the near-critical corridor this is the
fixed three-weight boundary $0,1,2$. The exceptional row is generated only
by $\operatorname{Int}[3,4]$.

For a hypothetical full-$D$ zero, every physical carry block with
$k_{\mathrm{leg}}+2\le j\le n-2$ lies in the Hall wedge. This is only an
affine-quiver membership theorem: it localizes possible failure of this test
to a bounded initial block and the terminal block, but does not identify the
global zero obstruction with boundary gluing.

The ordinary BHC closure-computation gates are therefore analytically
superseded. A viable continuation must retain structure erased by interval
splitting and derived closure: the distinguished legal-Pascal filtration,
positivity/incidence, cyclic rerooting, and exact boundary transport. The
received “standardly filtered Hall” construction is a proposal with no exact
category or positive lift yet defined; it remains a theory gate rather than
a runnable compute phase.

BHC Direction 01, `BHC01-CDIR-01`, IA Direction 12, and State Packet 13.4
were intentionally not reconciled in this entry.

---

## Entry 5 — Filtered Cyclic Boundary Epoch Activated

**Date:** 2026-08-24

**Status:** completed explicit strategy reconciliation; theory-only; no
computation authorized

The accepted IA reset freezes BHC Direction 01 and `BHC01-CDIR-01` and
activates
[`BHC Direction 02`](./directions/bhc-directions-02.md) under
[`IA Direction 13`](../directions/ia-directions-13.md). The ordinary legal
closure gates are closed by `BHC-R8`--`BHC-R10`; their finite enlargement is
not an active compute route.

The successor requires, in order: an exact filtered legal-Pascal category, a
separately proved boundary source replacing the ineligible raw carry object,
functorial cyclic rerooting, and a relative obstruction not determined by
character or `BHC-R9a`. Positivity/legal incidence is a separate layer.
Geometry, Hall/Hecke propagation, and Langlands language remain gated until
those objects and maps exist.

No BHC compute successor exists. One becomes eligible only after the filtered
category and boundary source admit a finite exact witness-preserving
presentation and a concrete falsification predicate. State Packet 13.4 was
not edited.

---

## Entry 6 — Standard Phasewise BHC Closed And Put On Hold

**Date:** 2026-08-24

**Status:** completed final theory-return integration; `BHC-R11`--`BHC-R13`
promoted; BHC workspace on hold; no computation authorized

The received final push is preserved byte-exactly at
[`BHC-final-return-20260824.txt`](./snapshots/BHC-final-return-20260824.txt)
and reconciled in
[`BHC-final-return-audit.md`](./BHC-final-return-audit.md).

For every rooted word, denominator clearing by
$c=\operatorname{Cof}_D(w)$ produces integral positive cyclic channel ranks

```math
\operatorname{CarRank}_t(w)=c\,c_t^{\mathrm{orb}}
=c\frac{x_t+w_t}{2}.
```

The associated phase-presented Pascal object has a canonical tensor
multifiltration and a stable one-step rerooting isomorphism obtained by
matching identical labeled blocks. The correct filtration statement retains
absolute cyclic labels, or transports the root-relative phase flag; two
unshifted relative phase flags are not literally preserved. The labeled full
return is the identity, and the construction exists for every word after
denominator clearing, not only on the zero fiber.

The cyclic rank vector satisfies

```math
2R_{t+1}=(1+2w_t)R_t+c(w_{t+1}-w_t),
\qquad
R_t\equiv w_t\oplus w_{t+1}\pmod2,
```

and reconstructs the complete word, cofactor, rational orbit, and root
displacements. On canonical legal words it is injective and therefore carries
$\log_2(n^{-1}\binom nu)=nH_2(u/n)-O(\log n)$ bits in the cardinality sense.
This is not a general analytic-complexity lower bound.

Under independent full automorphism groups of adjacent multiplicity spaces,
the rank laws canonically supply no nonzero adjacent-channel map, proper
subspace, quotient, or boundary line. This proves a standard phasewise
firewall only. The return's stronger claims about all Hall, Yoneda, derived,
$K$-theoretic, mapping-cone, Rees, or torsion operations were not promoted;
they require a broader formal classification not supplied by the block
calculation.

BHC Direction 02 is frozen and the workspace is on hold. Re-entry requires
independently defined integral legal incidence or geometric correspondence
data escaping the multiplicity-symmetry hypothesis. The proposed multiseam
state-complexity reorientation is recorded for the later explicit IA
strategy reconciliation. IA Direction 13 and State Packet 13.4 were not
edited in this integration.
