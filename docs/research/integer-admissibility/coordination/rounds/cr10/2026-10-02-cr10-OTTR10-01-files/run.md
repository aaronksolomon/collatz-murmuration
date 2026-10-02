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
