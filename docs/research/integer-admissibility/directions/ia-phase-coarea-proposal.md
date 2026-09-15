# IA Strategy Proposal — Legal Geometry And Full Phase

Date: 2026-09-10.

Status: **reviewed proposal; emphasis adopted with scope corrections on 2026-09-11**.
[IA 16.5](ia-directions-16.5.md) now governs: first evaluate additional
structure forced by phase-minimality, retaining the broader fronts.
The original proposal below is context, not a second active strategy;
its proposed routes remain unproved and authorize no computation.

Basis: the [bridge-phase theory return](../shared-research/tractable-row-atlas/snapshots/2026-09-10-bridge-phase-return.txt),
its [claim and notation audit](../shared-research/tractable-row-atlas/audits/TRA-bridge-phase-audit.md),
and [TRA work 02, Entry 26](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md#entry-26-bridge-phase-synthesis-and-scope-reconciliation).
The corrected mathematics, rather than the return's broader rhetoric,
governs this proposal.

## 1. Proposed Change Of Emphasis

Make the interaction of **canonical legal geometry and the distinguished
full-determinant phase** the principal object of the next theory evaluation.
Use the global bridge/order-ideal domain to seek a restriction necessary for
zero, or a strict legal removal preserving zero. Treat renewal, density,
carry repair and scalar scores as supporting mechanisms whose value is
measured by the connector they supply to that global problem.

The motivating synthesis is that recent local calculations have often
returned to parity composition and scalar orbit arithmetic, while the
project's richer geometry supplies containment, nested levels, legal
completion and exact phase-preserving deformation. These structures merit
a direct test of their theorem-producing value. The proposal does not rest
on a claim that they contain information unavailable in a complete word:
an equivalent representation can make a uniform argument accessible.

This would move attention from further refinement of a selected TRA family
toward the existing zero-selectivity, severity and neutral-descent fronts.
TRA remains a source of exact interfaces and counterexamples; no theorem
currently makes its dense heads, carry 55 or renewal histories unavoidable
for every hypothetical cycle. Other approaches remain available when they
supply a precise global or physical connector.

## 2. The Shared Mathematical Object

Retain the coprime positive row domain

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
```

Write

```math
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,\qquad
L_0=L_u=0,\quad L_t\in\mathbb Z_{\ge0},\quad L_{t+1}\le L_t+a_t.
```

These conditions define the canonical legal bridges
$\mathcal L_{u,z}$. They reconstruct

```math
g_t(L)=a_t+L_t-L_{t+1},\qquad
w(L)=\prod_{t=0}^{u-1}10^{g_t(L)},\qquad
j_t(L)=\left\lfloor\frac{tn}{u}\right\rfloor-L_t,
\qquad
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t(L)}3^{u-1-t}.
```

The zero set is
$\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}$.
The governing objective remains exclusion of this set in the stated domain.
Signed and noncoprime extensions require their own hypotheses.

The legal correspondence also identifies $L$ with an order ideal $I(L)$
of the gaps of $\Gamma_{u,z}=\langle u,z\rangle$, ordered by
$x\preceq_\Gamma y$ when $y-x\in\Gamma_{u,z}$. Coordinatewise bridge
order is ideal containment. The full legal domain is a finite distributive
lattice. This does not make an arbitrary residue or state-window fiber a
sublattice.

Put $H=\max_tL_t$, $J_h^{\mathrm{temp}}=\{t:L_t\ge h\}$,
$\omega_t=2^{\lfloor tn/u\rfloor}3^{u-1-t}$ and
$\rho_{\mathrm{mech}}=\rho(w(0))$. The existing source-character and
coarea identities give the central equation for evaluation:

```math
\boxed{
L\in\mathcal Z_{u,z}
\iff
\rho_{\mathrm{mech}}\equiv
\sum_{h=1}^{H}2^{-h}
\sum_{t\in J_h^{\mathrm{temp}}}\omega_t\pmod D.
}
```

The exact integer sum on the right is
$\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L))$, where $S_+$ is the
established additive positive cell mass. Powers $2^{-h}$ may also be read
as modular inverses because $D$ is odd. This is the existing full target
in level coordinates, not a new independent obstruction.

## 3. Proved Inputs And Their Limits

The following imports motivate the evaluation; none supplies the proposed
phase/geometry connector by itself.

| Input | Established content | Boundary to retain |
|---|---|---|
| [IA-R2.10–R2.11](../results/ia-canonical-results.md#exact-legal-language-and-coarea) | Exact legal language and additive rooted-loss decomposition on nested levels | A target representation is not an exclusion argument |
| [TRA-S97](../shared-research/tractable-row-atlas/results/tra-sync-results.md#tra-s97--fixed-channel-composition-and-reconstruction-boundary) | A fixed odd-phase channel's composition scores depend only on its endpoint-height difference; internal numerators can vary | All indexed adjacent lengths reconstruct the bridge; no limit on all segment methods follows |
| [CBR-R3 and R5](../direct-exclusion/central-bridge/results/central-bridge-results.md) | Coarea budget and asymptotic Knight plateau floor for hypothetical coprime positive cycles | Distinct coordinate directions and different complexity measures |
| [SDP-R18l](../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md) | Nontrivial coprime positive cycles require support at least 1867 and at least 934 ideal minimal elements | These are necessary cycle conditions, not conditions on every legal laboratory word |
| [RR-R8.3](../descent-completion/relative-response/results/relative-response-results.md#rr-r8-canonical-synchronization-and-reversed-descendant-order) | Proper zero descendants correspond to an integral dyadic-source intersection | Characterization does not force that intersection to be nonempty |
| [OAC-R21](../descent-completion/order-apery-carry/results/order-apery-carry-results.md) | A particular exposed-ideal bottom-subset reduction fails | Its witness is not an actual zero ideal; all zero-restricted bottom arguments are not ruled out |

For the two directional geometries, set $r=[zt]_u$,
$t(r)=[z^{-1}r]_u$, $L_r^{\mathrm K}=L_{t(r)}$ and
$J_h=\{r:L_r^{\mathrm K}\ge h\}$. Both sets and weights must be
permuted: the phase sum uses $\omega_{t(r)}$ in Knight coordinates.
With $|\partial_qJ|=\sum_r|\mathbf1_J(r)-\mathbf1_J(r-q)|$,

```math
\sum_h|\partial_zJ_h|=2\operatorname{rise}(L)\le2z,\qquad
\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+.
```

The plateau floor is

```math
\operatorname{plat}_{\mathrm K}(L)
:=1+\#\{1\le r<u:L_r^{\mathrm K}\ne L_{r-1}^{\mathrm K}\}
\ge(\sqrt{\log_2 3}-o(1))\sqrt u
```

along hypothetical coprime positive cycles as $u\to\infty$. This plateau
count is not $\sum_h|\partial_1J_h|$, which counts absolute height jumps.
The opportunity is to couple these constraints to the weighted phase;
the existence of two directional descriptions alone supplies no such law.

## 4. Two Proposed Theory Routes

### BP-1 — Phase–Coarea Incompatibility

Find a uniform restriction on legal nested level placement and its weighted
phase that excludes the displayed target congruence. A permitted intermediate
route is to identify a class $\mathcal A_{u,z}\subseteq\mathcal L_{u,z}$
and prove both

```math
\mathcal Z_{u,z}\subseteq\mathcal A_{u,z},\qquad
0\notin\{[\rho(w(L))]_D:L\in\mathcal A_{u,z}\}.
```

The first inclusion is a separate necessary-condition obligation, not an
assumption licensed by an interesting family or a successful finite panel.
Possible ingredients include directional boundary constraints, support,
legal nesting and phase placement. The evaluation should identify a
specific implication and its adverse case before choosing a statistic.
The target need not be uniquely distinguishable from every other residue:
sound rejecting classes covering all zeros would also suffice.

### BP-2 — Same-Phase Legal Descent

Seek a theorem that every hypothetical zero ideal has a proper legal
subideal of the same phase:

```math
L\in\mathcal Z_{u,z}
\Longrightarrow
\exists K\in\mathcal L_{u,z}:\quad
I(K)\subsetneq I(L),\qquad
D\mid S_+(I(L)\setminus I(K)).
```

The mass identity then gives $K\in\mathcal Z_{u,z}$. A uniform theorem
of this form contradicts a minimal zero in the finite legal lattice, with
terminal cases explicitly handled. A theorem only for a subclass needs a
coverage or entry argument. The task is to force existence of the legal
neutral removal, not merely to characterize possible removals.

Use the existing response/intersection framework where it helps. Global
compensated removal is a candidate, not a mandated architecture. Neither
exposure, positive mass, repeated labels nor an entrance-changing repair
alone preserves the required full-$D$ zero.

## 5. Adverse Outcomes And Productive Successors

Expected difficulties come first: summaries may discard relevant phase,
exact phase data may merely reconstruct the answer, and the chosen physical
population may be empty. Use these branch contracts when evaluating a
concrete route; they are not probe authorization.

| Node and discriminator | Preserved payload | Successor or terminal scope |
|---|---|---|
| BP-0: the proposed data already determine the target | Exact decoder and declared information/cost model | Terminal boundary for an independent-information claim; any claimed gain must instead be a uniform theorem or a separately costed decision advantage |
| BP-0: no relevant physical or zero-compatible population exists in the chosen finite domain | Exact failed predicate and domain; distinguish actual zeros from a declared relaxation | Terminal calibration outcome; BP-C asks which independently justified class contains the required hypothetical zeros |
| BP-1: a coarse geometric restriction permits differing phases or its strongest necessary test never fires | Legal counterpair/family, retained statistics and surviving parameters | Scoped failure of that restriction; BP-2 may use the preserved configurations to ask for a legal neutral removal under a specified rule |
| BP-1: a uniform incompatibility holds | Exact legal class, modular/inequality certificate and row hypotheses | BP-C unless the theorem already covers the entire required zero domain |
| BP-1: only finite separation is observed | Complete tested domain, candidate law and smallest adverse controls | Precise uniform coupling conjecture plus its necessity debt; no zero theorem from the finite observation |
| BP-2: uniform strict same-phase removal is proved | Legal descendant, exact neutral mass, decreasing ideal size and terminal handling | Minimal-zero contradiction on the covered domain; BP-C for any omitted class |
| BP-2: a declared removal class fails maximally | Full unavailable-move certificate and baseline assumptions; actual-zero status stated | Terminal limitation of that removal class; a broader rule requires an explicit new proposal, not a larger search within the exhausted class |
| BP-C: required zero inclusion and all physical transfer conditions hold | Coverage proof, canonical rooting, full determinant and state hypotheses | Generic exclusion in precisely that domain |
| BP-C: inclusion or transfer fails | First missing implication and preserved free parameters | Retain the scoped theorem and export that exact realization/coverage question; no automatic census expansion |

BP-C is the common coverage/transfer node. Generic positive-cycle claims
must retain prime as well as composite determinants and the actual cycle
constraints. In the retained hard corner these include
$0<n-u\log_2 3\le z/2^{71}$ and the imported state window
$2^{71}\le x\le\lfloor m_{\mathrm{mech}}(n,u)\rfloor$, where
$m_{\mathrm{mech}}=\rho_{\mathrm{mech}}/D$.
A theorem on the full legal domain can avoid using those restrictions;
a theorem invoking them must prove the relevant transfer.

## 6. Role Of Computation And Existing Local Work

The next useful deliverable is a theory statement or a precisely scoped
counterfamily, with a concrete observation/removal class and its information
boundary. A compute companion should follow only when it can discriminate
that statement on a defined population.

The return's proposed tuple of directional boundaries and every level's
phase sum needs revision: the complete indexed phase sums already determine
the zero test. Such data are valid audit records, but perfect classification
from them is not new evidence for geometric discrimination. Likewise,
missing residues have no bridge samples. A matched-hole study must define
a target-indexed envelope or feasibility predicate on empty targets as well
as occupied ones. A finite null limits only that declared statistic and
population, not all coarea methods.

Retain TRA-S95–S96, the carry classifications, physical-window reductions
and proper-policy certificates as proved tools and calibration. The recent
finite policy advantage was absorbed by an elementary power-of-two capture
test; this requires strong scalar controls in comparable experiments, not
abandonment of every observation method. Scalar improvements remain relevant
when they establish zero necessity, physical incompatibility or a proved
advantage under an explicit cost model. No larger tail, head, policy or row
census is implied by this proposal.

## 7. Evaluation And Adoption

Evaluate the proposal against three questions:

1. Does one of the proposed geometric formulations expose a specific
   implication toward exclusion or neutral descent, with its hypotheses
   and likely failure mode made explicit?
2. Does the proposed use of the representation do more than restate the
   full endpoint test, and can its role be explained without claiming that
   equivalent coordinates contain independent information?
3. Can the route cover the relevant zero domain, or export a precise
   realization/coverage debt rather than accumulate special families?

The theory agent may recommend either route, another connector or retention
of the current emphasis. The [literature comparison record](../shared-research/tractable-row-atlas/references/sources.md)
keeps novelty provisional: classical parity arithmetic, Christoffel
extremality and semimodule/path antecedents already exist. The evaluation
concerns mathematical usefulness of the specific coupling, not a presumed
priority claim for its vocabulary.

Adoption would require an explicit reconciliation of the active direction
and its program-level pointer, preserving earlier epochs and local records.
Until that decision, this document is the reviewable proposal only.
