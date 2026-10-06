# Shared-history and residual-root laboratory 04

Date: 2026-09-13. Status: completed bounded local round, authorized by the user's request
to seek further orders of magnitude of reduction and study the hard remainder.
Imports: [DX-R5–R7](../results/DX-factor-results.md) and
[preceding round](DX-root-lab-03.md). No canonical strategy reconciliation.

## Exact objects and certificate boundary

Use the named positive row $(n,u)=(217976794617,137528045312)$ and the
conservative root envelope $0<x<2^{75}$, $x\equiv3\pmod4$.
Let $\mathscr S_{75}$ be its roots whose first 75 parity bits are canonical
legal. Its exact size is $31122659145833916004$ (DX-R6 recurrence).
This is a superset, not the actual zero-root set. A sampled reduction is not
an exhaustive count or a zero-exclusion theorem.

For a prefix $P$ of length $b$, weight $q$, entrance $r$ and endpoint $e$,
```math
T^b(r+2^bk)=e+3^qk,\qquad 0\le e<3^q.
```
Two legal prefixes with the same $(b,q,e)$ give the **same future state for
the same free quotient $k$**. All future parity-deadline failures transfer
between them. Thus depth, weight and exact endpoint form an exact quotient
for counting canonical histories over a full dyadic envelope. Multiplicity
counts roots, not alternative continuations of one root.

The endpoint inequality follows inductively from the root-bit lift
$v=e+\beta3^q$, $\beta\in\{0,1\}$, followed by $T(v)$.
This quotient preserves future deadline tests, not the separate final target
$T^n(x)=x$: distinct initial roots can share a future without sharing their
return condition. Arbitrary smaller-preimage or descent-to-start sieves are
not licensed for this sparse canonical-root population.

## Selective outcome tree

| Node / discriminator (adverse first) | Durable payload | Successor / terminal conclusion |
|---|---|---|
| H0: exact endpoint quotient grows nearly as fast as legal histories | Per-depth multiplicities, least collision/alias, state ceiling frontier | H1 measures the actual post-75 tail; terminal measured limitation of this quotient, not of all common certificates. |
| H0: substantial compression develops | Exact quotient transitions and root masses | Extend only within the preregistered depth/state budget; H1 still tests whether remaining tails reject. |
| H0: no collisions | Exact injectivity on the tested prefixes | H1; export whether this injectivity admits a symbolic extension, with the exact coordinate class fixed. |
| H1: survival remains large or concentrates in a hard stratum (expected worst branch) | Uniform sample, first failures, weight/run/size strata, worst histories | H2 deliberately attacks high-initial-run controls; preserve any lower-complexity surviving counterexample to that description. |
| H1: survival falls by several orders | Counts and confidence bounds by fixed horizon, full worst histories | H2 checks a rare structured family that uniform sampling may miss. The gain is post-pinning statistical evidence, not a common-cover certificate. |
| H1: no survivors at the horizon | Exact sampled failures and binomial upper bound | H2; never infer empty whole fiber or omit the unobserved tail. |
| H2: long-run family survives | Exact survivor subset / explicit trajectories and available slack | Terminal precise theory debt: control $T^j(3^{60}y-1)$ uniformly over the surviving parameter set, with all prior/terminal conditions retained. |
| H2: family closes | Full finite parameter cover and maximal failure depth | Finite common *family scope*, with certificate-sharing cost separately audited; no extrapolation to other prefixes or larger free quotients. |
| Any: budget/overflow/model mismatch | Flushed accepted samples, frontiers, counts and offending integers | Exact remaining finite obligation; invalid-model outcomes suspend dependent phases. |

Pre-run expectation: little enough quotient compression that reaching 75 by
exact endpoint-state enumeration remains prohibitive; appreciable further
tail rejection but sparse unusually long histories. Distinguish the costs of
counting, generating, simulating and certifying a family. The high-run control
is not a proposed characterization unless adversarial data support it.

## Bounded continuation after H0–H2

H0 reached its state ceiling without collisions; H1 has no sample survivor
at 500; H2 has nine at 500 and closes at 633. Before further compute:

| Node / discriminator | Durable payload | Successor / terminal conclusion |
|---|---|---|
| H3: the affine-offset width bounds endpoint multiplicity by a small constant | Exact per-weight width and resulting state-count lower bound | Terminal limitation of equal-depth/equal-weight/exact-endpoint merging; H4 characterizes tails without claiming a cheap cover. |
| H3: the width permits large merging | Exact permissive weight strata, not demonstrated mergers | Export the finite collision equation in those strata; no claim of attained compression. |
| H4: high-weight strata carry late survivors | Exact stratum populations, unbiased within-stratum draws, all worst histories | Residual obligation indexed by weight and actual endpoint, not initial-run length alone. |
| H4: all sampled/exhausted strata fail by 1000 | Separate exact tiny-stratum closures and sampled nonobservations | Terminal bounded distributional evidence; no exhaustive mixture closure. |
| H1 confirmation: a fresh fixed-size sample finds late survivors | Full trajectories, fixed-horizon counts | Update residual description; no data-dependent sample enlargement. |
| H1 confirmation: none at 500/1000 | Fixed-size pointwise confidence bound | Terminal population-fraction estimate, explicitly not a counting/generation algorithm. |
| Any continuation: cap or identity mismatch | Exact completed strata, partial records or failing equality | No completeness claim; suspend dependent inferences on an identity mismatch. |

H3 uses $\rho(P)/3^q=\sum_{i<q}2^{j_i}/3^{i+1}$ and
$i\le j_i\le\min(\lfloor in/u\rfloor,b-q+i)$. Histories with the same
$(b,q,e)$ have root differences equal to differences of these normalized
offsets; canonical roots are $3\bmod4$. This controls the multiplicity of
this quotient, not variable-time coalescence or other certificate languages.

H4 deliberately oversamples rare weights; never pool it as a uniform sample.
The independent H1 confirmation is fixed at one million new draws, not a
repeated-until-empty experiment. These phases define the remaining exact
cover obligation without an automatic sample-size escalation.

### H5: variable-time tail-certificate reuse

H3 bounds the fixed-depth quotient by three histories per state at depth 75.
The broader comparator uses an actual shared integer endpoint $y$ at possibly
different depths. A witnessed $d$-step future of $y$ with $c$ odd steps rejects
an arrival $(b,q)$ whenever $nq-ub<ud-nc$ and $b+d\le n$.
This is a sufficient lower-barrier failure, not descent below the starting root.

| Discriminator | Durable payload | Terminal conclusion / exact successor debt |
|---|---|---|
| Little or no cross-root reuse (expected for uniform sparse roots) | Unique-root counts, tested endpoints, cache evictions, tail-work savings | Measured limit of the declared bounded exact-state cache; a broader cover must share more than literal endpoint equality. |
| Material reuse, especially in rare families | Every referenced tail certificate, arrival slack and saved-work counts | Exact finite shared-tail scope; remaining debt is a generative family cover avoiding visits to every initial root. |
| Hits mostly duplicates or already basin-screened roots | Deduplicated and initially screened cohorts | No claimed reduction for the genuinely residual population. |
| Cache ceiling or unresolved input | Eviction counters or uncached unresolved trajectories | Eviction affects hit power, not proof soundness; an unresolved input supplies no failure certificate. |
| Replay or certificate mismatch | Both source and target witnesses | Stop dependent inference; preserve the failed transfer equation. |

H5 reuses saved data, with a fixed bounded cache and no new random population.
It audits potential *post-pin tail work*, not a reduction in roots that must
be generated or pinned. This distinction is part of every reported gain.

## Completion

H0 retained its capped frontier; H1–H5 completed. DX-R8–R10 give the exact
connectors, the scoped entropy limit and a long-run ancestral cover.
The [work ledger, Entries 11–13](../work/DX-work-01.md) records the theory,
finite outcomes and the explicit unrun H6 legal-preimage-cover successor.
No generic row exclusion or additional orders of magnitude of certified
representative reduction were obtained. No job from this round remains.
