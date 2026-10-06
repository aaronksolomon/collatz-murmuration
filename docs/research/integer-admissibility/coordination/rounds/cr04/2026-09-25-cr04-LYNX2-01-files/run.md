# LYNX2/01 bounded research run

Status: both preregistered phases completed; exact executed artifacts published and blob-verified. Date: 2026-09-25 (America/Los_Angeles).  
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

### Phase 2 completed — exact certificates

Preregistration commit `9ec9e67bda22f0a11901a06dc88b4f96a3088a63`, published before execution. The command above completed all cases in 3.314315112 seconds in the same environment.

| $(m,r,s)$ | Targets | Exact common distributions | Exact separators | LP/criterion disagreements | Certificate failures | Largest distribution support |
|---|---:|---:|---:|---:|---:|---:|
| $(6,2,1)$ | 101 | 82 | 19 | 0 | 0 | 12 |
| $(7,2,1)$ | 100 | 94 | 6 | 0 | 0 | 14 |
| $(8,2,1)$ | 100 | 95 | 5 | 0 | 0 | 16 |
| $(9,2,1)$ | 100 | 99 | 1 | 0 | 0 | 18 |
| $(10,3,2)$ | 100 | 76 | 24 | 0 | 0 | 20 |
| **Total** | **501** | **446** | **55** | **0** | **0** | **20** |

Every positive certificate was checked with exact Fraction arithmetic for nonnegative probability, total mass one, the same input marginals, profilewise disjoint orientation/count balance and support on the two adjacent layers. Every negative certificate was checked exactly against the rational target and all enumerated legal vertices. The direct vertex-membership LP comparison is numerical, but neither a positive nor a negative disposition depends only on that floating-point comparison. The output retains representative positive and negative certificates per case; the fixed seed and delivered source reconstruct all 501 targets and certificates. It does not contain 501 separately serialized certificates.

No discrepancy, failed invocation, interrupted case, additional domain or dependency installation occurred. These are same-author bounded mechanical checks. They do not certify all parameters, actual R1 roots or independent mathematical review. The universal claim is supported by the separate analytic proof and its separately recorded review.

## Delivered artifacts and byte verification

All four artifacts below were fetched through the authenticated GitHub directory interface after publication. Each returned Git blob SHA equals the SHA computed from the exact executed local bytes. Local `__pycache__` is incidental and was not delivered.

| Artifact | Git blob | SHA-256 |
|---|---|---|
| [Phase 1 source](code/asymmetric_code_audit.py) | `e7266c5f5f89815ca66246671e7954aed3dba32a` | `c11a11779ac01e45ef9bc990130b70452743f5ab6c650450d0148a01fd74ccb7` |
| [Phase 1 output](data/asymmetric-code-audit.json) | `1bec3dc110a40f049ca129a4e5125b146973dad8` | `2b1e07c7e10ccc16210ee9608a528cc2e121153521fe713b83bfae33de206d78` |
| [Phase 2 source / constructor](code/adjacent_layer_audit.py) | `6c67bc7d6e8f85b45f74d7228dd2206d0ea2c62c` | `1bed6c939dc7be2509092f0f729c9c3541ef2e2f249b2cd481ae6963b35b747e` |
| [Phase 2 output / sample certificates](data/adjacent-layer-audit.json) | `0cc3f697c0a902ae7f56ed9895069813eba23d4a` | `471fd2ee2e75795dd936d6fcc1929ee08a07ec0b02e9c2fec84eed684171534f` |

Publication commits respectively: `ea5a48bfc87f4f33dfc7fe216120045139ecd3f6`, `8783af04840d6fedb666d3281eac433c27409575`, `373e5c3d17eaebcb4007516927adc3a8cdd4581c`, `dd282ce01e776c611ba9c98399c9d4786bf65a13`.

The [L1–L4 analytic proof](results/asymmetric-admission.md) is the principal theorem source. The [OTTR2 review and L5 sharper cuts](results/mechanical-cut-review.md) are analytic only; neither computation above is represented as an audit of those later cut constants or their actual SG3 embedding. No canonical promotion is performed by this record.
