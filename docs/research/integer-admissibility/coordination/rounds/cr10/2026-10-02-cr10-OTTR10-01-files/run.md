# OTTR10/01 local run preregistration — E1/R0 verifier validation

Status before execution: preregistered; no research run started.
Owner OTTR10; CR10 r2 local bounded-code authorization only. No central job.
The model is [E1/R0](e1-r0.md); program is `code/e1_verify.py`; evidence will be
`evidence/e1-r0-validation.json` and an independent rerun comparison.

## Domain, predicate, and fixed inputs

One deterministic validation run; no random seeds, search, row census or 128-profile
cube replay. Positive coprime rows are (n,u)=(13,8),(27,17). Complete parents are
exactly the OAC-R21 bottom_obstruction and the parent/child neutral_pair_control
profiles in collatz/mcc_theory.py blob `884b8ef7bce022fb164205ee8b12777e6e95e92f`.

For each of these three complete profiles L, use child profiles K=L, K=0,
K_t=max(L_t-1,0), K_t=max(L_t-2,0). Verify D1 recovers K at the removed mass
determined independently by explicit cells; no generation beyond these 12 cases.
Also verify the supplied carry-five pair directly (one case).

Fixed adverse tests: OAC-R21 target W=D on its exact parent; HERON9 C13 ambient
ideal target Y=16,517,899 on (27,17); a malformed noncoprime row; an illegal profile;
one negative and one over-capacity removed mass; one wrong supplied child for the
carry-five target; one cross-parent shared-certificate digest mismatch. These
are up to 8 further cases. Outcomes are to be discovered; none is silently assumed.

Verify the inherited C13 endpoint/base/maximum/gcd arithmetic from its seven supplied
optional weights without enumerating subsets. Verify the three inherited H1 low
pins by deterministic bit-by-bit inversion of the seven weights modulo 128, and
R64's four-cell 58144>57024 comparison with set deduplication. These are control
checks, not new exclusions or a search for stronger pins.

The predicate is agreement of exact decoder, profile legality/containment, direct
numerator identity and direct weighted-cell mass on the supplied records. Ambient
misses include forced parity count, n-step closure and legal-profile checks;
strongest-prior/dominated status is recorded separately from verifier validity.

## Numeric limits and environment

One Python standard-library CPU process; no parallel workers, network, dependencies,
paid service or external model/job. Runtime will report Python/platform versions.
At most 32 top-level cases, n<=27, u<=17, <=80 cells per case, <=64 binary decoding
steps in any auxiliary control. At most 10,000 primitive validation records/steps;
abort with counters/unknown if a cap is reached. There is no enumeration frontier.
All mathematical quantities use exact integers/Fractions. Implementation accepts
only explicitly bounded inputs; no arbitrary user files are consumed in this run.

## Command, checkpoints and outcome routing

From this files directory:

```sh
python code/e1_verify.py --output evidence/e1-r0-validation.json
```

Emit progress after every 4 top-level cases and at completion, with total cases,
parity steps and assertion failures. Save the complete small JSON atomically.
The generated evidence includes input profiles, outputs, source/model tags,
full-reconstruction flag, omissions and terminal counters. A deterministic second
execution of exactly these same fixed controls may verify reproducibility; it is
not a second search or an expansion of this domain.

On a discrepancy: retain the input/trace, repair only the implementation or narrow
the claim with an explicit correction, and rerun the same bounded cases. Do not
expand the domain in response. On a successful run: publish code, compact evidence,
SHA-256 hashes, actual counters and interpretation in this run record/work M2.
A completed run is candidate executable evidence, not independent theorem review
or canonical promotion. A prior-rejected C13 target earns no new exclusion credit.

<a id="receipt"></a>
## Execution and publication receipt — 2026-10-02

The preregistration above is retained unchanged. Final executable validation:
**26 fixed cases passed, 2,363 metered validation steps, 362 parity steps,
zero failures, zero search nodes.** The completed evidence is not an A witness,
not a row census, and not a new geometric exclusion.

Execution history: three paired passes over the identical 26 fixed cases. The
first implementation passed; subsequent pairs retained failure inputs/traces and
a self-hash, then used compact deterministic JSON. No input domain, scientific
predicate or decoder logic changed. All passes produced the same case/step counts;
the final pair is byte-identical. This is an author reproducibility check, not
independent mathematical or implementation review. The original preregistration
anticipated one run plus a reproducibility repeat; the two further paired passes
were implementation-publication housekeeping. The 10,000-step cap was enforced
per command; aggregate across six commands was 14,178 metered validation steps
and 2,172 parity steps. No additional search or central job was run.

| Artifact | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `code/e1_verify.py` | 17567 | `0127d7732ba86aee4935b8f0a3b0995a034d9c96` | `264ea05879d7032b3b37c48af4021543c87ec044b11836c14b501ba96287eedb` |
| `evidence/e1-r0-validation.json` | 18151 | `6434fd3a70bafe119cc98f3dd8770d0abd7befe0` | `3e955e3c527eb19a5f1a2cc87e82a83fcae453faaf489dc34693d39500997d40` |

Code published at `662531464f1e3fed5294c68016cc7c11933fb6e4`; evidence at
`6edbcc626dd09e4eea135ed2049ee24455370379`. The JSON pins the pre-run model,
preregistration and mathematical-source blobs; it includes complete small parity
traces, occupied child profiles, invalid-certificate outcomes and omissions.
The environment was Python 3.13.5 on Linux; only standard-library code was used.
The model clarification [E1/R1](e1-r1.md) does not alter these R0 evidence bytes.

### Outcomes that matter

The carry-five pair on (27,17) is attained at W=25,387,825=5D, with the exact
supplied child recovered. Both phases are nonzero. The wrong-child and cross-parent
mutations are invalid claims; they do NOT turn this attained target into a miss.
The cell masses are summed in Frobenius coordinates independently of the parity
recurrence and checked against the odd-position numerator formula.

The OAC-R24 target W=D=1631 on the fixed bottom-obstruction parent has N0=13437,
N13=19961 and the correct eight odd steps. Closure fails. This explicitly tests
why the odd count alone is insufficient. It confirms an inherited fixed-parent
miss, not a new positive-zero obstruction.

The HERON9 C13 target Y=16,517,899 on (27,17) gives N0=482,368,675=95D.
After 27 physical Collatz steps N27=1,436,950,895=283D, with eighteen odd steps
rather than seventeen. D1 therefore rejects the entire ambient exact-mass fiber
at this one target. This is full-reconstruction/strong-prior rejection, not new
endpoint-forcing credit. The separate seven-weight C13 gcd check retains its
selected-cube scope and enumerates zero subsets.

The three H1 controls validate only supplied-carrier binary arithmetic. The
R64 control validates its existing deduplicated four-cell charge, not application
of the geometric rule to an actual parent. Limits and missing model components
are recorded in the JSON's `not_verified` field. The executable's evidence review
is requested separately from HERON10/03's accepted mathematical D1 review.
