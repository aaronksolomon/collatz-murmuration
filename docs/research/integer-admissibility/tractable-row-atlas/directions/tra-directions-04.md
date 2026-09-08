# TRA-04 — Boundary And Prehistory Scaling

Date: 2026-09-07

Status: active local theory/compute design from the requested reconciliation;
no new probe authorized. Supersedes [TRA-03](./tra-directions-03.md).
Companion: [TRA04-CDIR-04](../compute-directions/TRA04-CDIR-04.md).
Record: [work ledger](../tractable-row-atlas-work.md).
Theory: [TRA-S6–S13](../tra-sync-results.md).
Finite baseline: [consolidated report](../compute-returns/TRA-finite-01.md).

## 1. Question And Change

Does the hardest legal hidden connection become easier to rule out as row
size grows, once redundant observations and hypothetical state ambiguity
have been removed? Distinguish a useful necessary-condition separator from
an exact restatement or enumeration of the closing equation.

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
```

The complete small-row work gives proper rejecting single-root coverage on
both tested rows. Its 23 proper initial state survivors include 21 failures
of the pinned-prefix policy model; candidate evolution nevertheless rejects
20 before a lap. Neither coverage nor policy failure was transported to a
row family. These finite programs are complete, not queues for deeper runs.

The new GPT return supplies a uniform structural reduction (`TRA-S9`–`S12`):

- interior critical queries are absorbed by the decoded component and its
  earliest ternary residue;
- a proper transcript has at most two observed components and a basis of
  at most four original observations;
- with one pinned component, all physical hidden words are positive integer
  prehistories of its entrance, with their incoming states in one progression.

The bound is on a transcript's representation, not four adaptive queries,
four scalar parameters, or constant bit/derivation cost. Each retained
observation may still encode a linearly long word. Prime $D$ is allowed;
the theorem does not assert infinitely many prime determinants.

The expected hard branch is a proper carrier with a nonempty hidden-window
family but a missing distinguished entrance. Its exact geometry and the cost
of rejecting that entrance, rather than interior query depth, are the target.

## 2. Typed Objects And Scaling Baselines

Fix the physically indexed prior $\Omega$ and a compatible transcript $\tau$.
Properness means at least two necklaces and two canonical phases in the
complete physical carrier $\mathcal C_\tau$. Never replace it with a count
of remaining hypothetical integer states or window-filtered hidden paths.

For one observed component $Q$, use the `TRA-S12` notation:

```math
q=|Q|,\quad B_Q=|Q|_1,\quad N=n-q,\quad U=u-B_Q,\quad
\operatorname{CompState}_\tau(Q)=\{x_*\},\quad y_*=T_Q(x_*),
\quad M_{\mathrm{in}}=3^{B_Q-A},
```

where $A$ is the earliest critical prefix weight. Its hidden entrances are
$\operatorname{PreIn}_H(x_*)=(2^Nx_*-\rho(H))/3^U$ and are congruent to
$y_*$ modulo $M_{\mathrm{in}}$. `TRA-S13` gives exact backward generation
and its all-hidden-state window filter. Write

```math
\operatorname{InSet}_\tau^+
:=\operatorname{InSet}_\tau^{\mathbb Z_{>0}},\qquad
\operatorname{InSet}_\tau^V
:=\operatorname{InSet}_\tau^{[1,V]\cap\mathbb Z},\qquad
V=\left\lfloor\frac{2^z(3^u-2^u)}D\right\rfloor.
```

These abbreviations are local. Zero in the carrier is equivalent to
$y_*\in\operatorname{InSet}_\tau^V$; this exact test is a closure oracle,
not the sought new inequality. Empty $\operatorname{InSet}_\tau^V$ is a
stronger, sufficient family rejection. Nonempty sets may consist entirely
of nonclosing prehistories.

Established scaling baselines are controls, not new compute targets:

- [EIS-R23d](../../endpoint-image-tractability/endpoint-image-results.md#eis-r23d-absolute-bi-adic-state-pinning)
  pins every critical integer candidate eventually when $d_2=n-\log_2D=o(u)$;
  [CC-R11](../../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound)
  supplies $d_2=O(\log n)$. No threshold-tuning campaign is opened.
- [CRF-F8](../../constrained-rho-families/constrained-rho-families-results.md)
  bounds a canonical-root candidate by $\rho_{\mathrm{mech}}/D<0.211n^{14.3}$.
  This is not a bound for every physical root. Conditional short-seed
  reconstruction neither bounds rejection time nor identifies a physical word.
- Large suffix-residue capacities do not prove window survival, and small
  mean occupancy does not prove properness disappears. Neither is a probability
  model for zero. Proposed capacity exponents require a separate exact family
  statement before use; they are not imported as new results from discussion.

Use $n,u/n,d_2,q/n,U/N$ (when $N>0$), $M_{\mathrm{in}}/V$, actual-window
status, determinant type and physical prior as separate coordinates. A
single-root transcript has $B_Q=A$ and $M_{\mathrm{in}}=1$: the entrance
congruence then adds nothing. Preserve this expected null case.

## 3. Selective Outcome Tree

### S0 — Exact Generator And Model Replay

`TRA-S13` is the generator connector. Replay its unfiltered carrier against
the complete existing memberships, and replay absorption/component systems
against the saved joined observations. Verify priors, phase counts, parity,
and the full-determinant closure identity independently.

| Discriminator | Payload | Successor |
|---|---|---|
| Complete replay agrees | Bijection, component data and controls | S1 |
| Candidate state/observation has no physical realization | Empty generator with complete domain | Impossible-observation control; no proper-family claim; S2 if scale generation needs repair |
| Discrepancy or incomplete generation | First mismatch or exact unfinished frontier | Repair the affected connector/implementation; no downstream inference |

### S1 — Hidden-Window Fast Failure And Boundary Extensions

First classify all existing proper one-component state survivors. Include
proper compatible boundary extensions; this is an existential transcript
inventory, not just branches admitted by an all-answer-proper policy.
Interior queries are replay controls, not new independent information.
Retain one common physical prior and at most four basis observations.

Compare a declared simple hidden-numerator hull, backward window filtering,
exact entrance membership, and deterministic forward evolution. Record which
step first supplies rejection; an enumerated exact entrance set is not a
new analytic separator merely because it excludes $y_*$.

| Discriminator | Payload | Successor |
|---|---|---|
| Nonempty $\operatorname{InSet}_\tau^V$, missing $y_*$, simple hull still contains $y_*$ | Full carrier, nonclosing window-valid prehistories, nearest entrances and failed hull | Expected hard branch: S2, then T1 |
| All tested proper families empty after hidden windows | Complete pruning certificates and first failing constraints | S2 tests transport; T1 seeks a sufficient family law, not extrapolation |
| A sound simple envelope rejects some proper family | Exact inequality, original carrier and strongest-baseline comparison | T1 before expanding that claim |
| Only congruence-one, impossible or nonproper examples occur | Exact type inventory and first loss of properness | B2 for available two-component survivors; otherwise S2 generator/availability test |
| A closure match appears | Complete word, integer states, prior and numerator identity | Stop affected runs for independent exact cycle audit; do not label a relaxed match a cycle |
| Enumeration cap | Complete cases and accepted witness/frontier stream | T1 receives an exact recurrence-compression debt; no scale-rate claim |

### S2 — Conditional Scaling, Not A New Full-Row Census

Open only after S1 identifies a nonvacuous discriminator and S0 validates the
generator. Use tractable discovery rows and adverse row gaps; movement toward
$n\sim10^2$–$10^3$ is an aspirational local panel, conditional on cost and
realized carriers. Do not reclassify small rows as actual-cycle-window rows.

Two sampling frames must remain separate:

1. **Canonical candidate pool:** all integers below the exact canonical
   envelope on an admitted row, or an explicitly incomplete/adversarial subset.
   Generate the first-critical forward prefix and its putative integer-state
   observation; use S0's inverse generator and the canonical prior to test
   physical realization. The prior's root restriction is not a free adaptive
   root-selection operation.
2. **Physical observation carriers:** complete old rows and explicitly
   selected realized carriers. These calibrate properness and coverage, not
   the frequency of canonical candidate trajectories.

Record the maximum declared forward rejection horizon divided by $n$, with
trivial-cycle entry, repeated state, window, parity-count and full closure
separated. Record reverse frontier growth and empty/nonempty hidden-window
families separately. A sampled maximum is a lower bound on the true maximum.
Do not fit a pooled law across unmatched density, determinant-gap or prior
strata; adversarial discovery is not confirmatory statistical evidence.

| Discriminator | Payload | Successor or conclusion |
|---|---|---|
| Worst survivors persist to a fixed fraction of a lap | Exact trajectories, compatible carriers where established, inverse frontiers | T1: parameterized survivor/cost family in the declared model |
| Complete candidate panels reject progressively earlier | Complete maxima, first-failure taxonomy and adverse-row controls | T1: formulate the uniform horizon/coverage implication; finite evidence only |
| Forward candidates are easy but inverse ambiguity/frontiers grow | Both costs on identical typed instances | T1: information versus generation-cost separation; no generic hardness claim |
| Proper examples or the hard row stratum disappear | Complete nonexistence certificate or incomplete search boundary | Availability/decoder question at T1; not zero exclusion by a sampled absence |
| Effects split by row regime or prior | Exact split, no pooled exponent | T1 on the split; no automatic panel enlargement |
| Resource cap | Worst accepted examples and unsearched recurrence states | T1 compression debt; no inference from runtime alone |

### T1 — Theory Extraction And Terminal Scope

Export one specific obligation, with its failed inequality or surviving family:

- **Separation:** find a sound envelope, order or congruence invariant of the
  retained prehistories that omits the forward exit without enumerating every
  hidden word. If absorbed by fixed-weight numerator bounds, retain that exact
  derivation; the candidate invariant supplies no new separation.
- **Availability:** force a qualifying proper certificate for each hypothetical
  zero in a stated row family. A local certificate or candidate-selected root
  is insufficient. Failure preserves the uncovered physical class.
- **Scaling:** prove a rejection-horizon bound or a parameterized surviving
  family under a fixed rule set. A full-lap control does not lower-bound all
  analytic methods. A recurrence compression must preserve counts, prior and
  worst witnesses, not merely an averaged distribution.

A proved family implication receives only its stated scope. A counterfamily
closes the proposed implication and preserves the escaping mode. If no such
statement follows, the terminal conclusion is that the tested finite
phenomenon supplies no uniform separation/complexity law; its exact family
and missing premise remain the handoff. No interior-depth revival follows.

## 4. Retained Unknowns And Conditional Second Front

**B2 — Two-component coupling.** This is the principal alternative if the
one-component route is absorbed or non-firing. First derive a joint generator
for both hidden connections with their shared physical prior and compatible
component states. Independent prehistory products are only a relaxation.
Then test whether both marginals survive but their joint set is empty. A
proper joint rejection exports its irredundant coupling to T1; equality with
the marginal baseline exports an absorption identity; a compatible joint
survivor exports its connecting words; failure to generate the joint set
exports the precise prior/connection constraint, not a false no-go theorem.
No B2 compute precedes that connector and a bounded preregistration.

Coarser observations, proper root-selection policies, stronger-scalar versus
relative-response tests, cut partition/tree gaps, and full legal-cover/RLL
dynamics remain open local interfaces. The four-observation theorem does
not settle any of them. They require their own discriminator, not automatic
activation when S1 is difficult. [TRA-03 Section 5](./tra-directions-03.md#5-secondary-fronts-and-branch-audit)
preserves their prior scope; [cut theory](../tra-results.md) and
[relative response](../../relative-response/relative-response-results.md)
remain available.

Branch audit: maximal first failure routes S2/T1; congruence-one and missing
physical realizations are explicit nulls; reconstruction stays separate from
integer pinning; scaling caps export exact recurrences; all-window survival
exports genuine prehistories rather than an invented opposite-sign alias.
No numerical constant improvement, full-row statistics restart, external
handoff or new computation is authorized by this direction.
