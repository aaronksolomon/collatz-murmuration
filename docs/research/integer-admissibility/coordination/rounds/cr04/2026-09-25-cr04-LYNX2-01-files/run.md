# LYNX2/01 bounded research run

Status: preregistered before execution. Date: 2026-09-25 (America/Los_Angeles).  
Owner: [LYNX2/01](../2026-09-25-cr04-LYNX2-01-work.md).  
Purpose: distinguish exact asymmetric resource admission from independently witnessed orientation/activation cardinality-code projections. This is bounded supporting exploration, not a root census, an R1-survivor assertion or canonical promotion.

## Domain and predicate

Components have symbols negative/zero/positive. In a deterministic legal profile their counts satisfy $P=r t$, $Q=s t$, with coprime positive integers $r,s$, $0\le t\le\lfloor m/(r+s)\rfloor$. The exact carrier contains all such disjoint symbol assignments.

The compared relaxation uses local simplex constraints and expected balance $s\sum p=r\sum q$, together with **separately witnessed** cardinality-code polytopes for negative indicators (cardinality a multiple of $r$), positive indicators (multiple of $s$), and active indicators (multiple of $r+s$). A comparison in the projection to a declared innovation map is a different, separately identified question; no root/innovation transfer is inferred from a marginal gap.

Fixed test domain: $(m,r,s)=(6,2,1),(7,2,1),(8,2,1),(9,2,1),(10,3,2)$. At most 200 integer-objective LP probes per case, plus at most 100 deterministic coordinate/subset objectives per case. Total at most 1,500 LP probes, fixed random seed 20260925. Enumerate at most $3^{10}$ symbol assignments and $2^{10}$ codewords per projection. Stop an execution block at 40 seconds and retain completed cases; no automatic expansion or dependency installation.

## Command and environment

Intended command: `python code/asymmetric_code_audit.py --output data/asymmetric-code-audit.json` from this matching files directory. Python 3 with standard library and preinstalled NumPy/SciPy; record actual versions in output. Exact carrier vertices and objective maxima use integers. LP uses preinstalled SciPy/HiGHS only to discover witnesses. Candidate rational witnesses are reconstructed with denominator at most 100000 and then checked exactly with `fractions.Fraction`, including all nonzero code-mixture weights and the legal-vertex separating bound.

If a found witness cannot be certified exactly, mark it numerical-only and do not use it as proof. An analytic proof remains the principal evidence. Missing executable output or interrupted cases remain explicitly incomplete.

## Checkpoints and intended artifacts

Save each completed case, probe count, largest exact-certified gap, exact carrier/codeword counts, solver outcomes, environment and elapsed time. Deliver the exact executed source under `code/`, compact witness/projection certificates and results under `data/` or `results/`, and append terminal counters here. No prior results or agents' files will be edited. Files not yet written are planned, not delivered.

## Execution outcomes

Not executed at preregistration. Append outcomes after the bounded run.

### Phase 1 completed

Preregistration commit `7ca60b8605cb96b8de7a006e7919310bb7eb4b5f`. Executed all five cases in 2.884 seconds on Python 3.13.5 / NumPy 2.3.5 / SciPy 1.17.0. Probe counts 218,221,224,227,230 (total 1,120); exact legal-vertex counts 76,211,589,1597,2731. No numerical support-function gap, no solver failure, no certification failure. No discrepant witness was found, so rational witness certification was not exercised. This is bounded numerical consistency evidence, not an exact universal equality proof. L1–L4 now supply an analytic proof and a declared actual Green-face application.

Executed artifacts: `code/asymmetric_code_audit.py` and `data/asymmetric-code-audit.json`, currently local in the owned matching directory; publication follows. No case or resource expansion occurred.

## Phase 2 — preregistered exact common-distribution and separator audit

**Not executed at this entry.** Same five $(m,r,s)$ cases, no larger parameters. Fixed seed 7432026. Per case generate 40 rational convex mixtures of legal configurations and 60 rational local-simplex points scaled downward in one orientation to satisfy exact mean balance; include the published six-component counterexample once. Total at most 501 targets. Compare L3's exact Fraction-based clipped-capacity decision to a direct legal-vertex membership LP (at most 501 LP calls).

For each accepted target, construct L2's two-layer split using one bounded two-color LP where needed (at most 501 additional calls), round the proposed split onto the common exact input-denominator grid, and verify every equation/inequality with Fraction arithmetic. Decompose each normalized three-row transportation table into integral assignments with a finite augmenting-path matching procedure; verify the combined distribution's nonnegative weights, total mass one, exact count balance profile-by-profile, same input marginals, and support only at floor/ceiling of tau. At most 6m positive-entry elimination steps per target are needed across the two tables; stop and flag any failure rather than silently relaxing a constraint.

For each rejected target, derive the violated fixed cardinality forbidden-set inequality (or the terminal layer cap) and verify its validity on every exact legal vertex using integer arithmetic, and its strict violation at the rational target. LP disagreement, nonexact reconstruction or an absent certificate is an explicit failure, not an accepted result.

Command: `python code/adjacent_layer_audit.py --output data/adjacent-layer-audit.json`. Use the same preinstalled environment; no installation. Stop a block at 40 seconds and save completed cases. Planned artifacts: exact executed checker/constructor, case counters and representative positive/negative certificates with enough data for independent replay. This is an author mechanical audit of the published theorem, not independent mathematical review or a root census.
