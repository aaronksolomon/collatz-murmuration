# CTF Rapid Cycle — Theory Review Provenance

Date: 2026-07-30

Status: local provenance companion; not part of the theory-agent submission

Matched prompt:
[`ctf-rapid-cycle-review-2026-07-30.md`](./ctf-rapid-cycle-review-2026-07-30.md)

## Inherited theory state

- Prior prompt:
  `docs/research/integer-admissibility/cap-tower-first-return/prompts/ctf-closure-handoff-2026-07-30.md`
- Prior prompt provenance:
  `docs/research/integer-admissibility/cap-tower-first-return/prompts/ctf-closure-handoff-2026-07-30-provenance.md`
- Returned synthesis snapshot:
  `docs/research/integer-admissibility/cap-tower-first-return/snapshots/ctf-closure-theory-return-2026-07-30.txt`
- Snapshot SHA-256:
  `f870c1130ad0800de139e697dd0720d94d85e358c7418106ba54aa70da6b22a2`

## Governing mathematical and research records

- Active work ledger:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-work-04.md`
- Proved results, including CTF-R13c and the imported exact interval
  identities:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-results.md`
- Empirical results:
  `docs/research/integer-admissibility/cap-tower-first-return/cap-tower-first-return-emp-results.md`
- Theory result index:
  `docs/research/theory-result-index.md`
- Canonical symbol registry:
  `docs/research/integer-admissibility/ia-canonical-symbol-glossary.md`
- Project-wide symbol glossary:
  `docs/research/symbol-glossary.md`
- Factual multi-run summary:
  `working_data/cap_tower_first_return/ctf_closure_rapid_cycle_20260730_summary.md`

## Preregistrations and pins

### Main exact scans

- Preregistration:
  `docs/research/integer-admissibility/cap-tower-first-return/ctf-closure-rapid-cycle-preregistration.md`
- Current preregistration SHA-256 after notation-only repair:
  `77baf86c992ca5c94338b906f0688d872bcdde27861ce7b9524ed7c20c4d1fa7`
- Launch-time notation-equivalent preregistration SHA-256:
  `7b525a3508fae6a2d53f51f70a6e07e2fa1a8d41e636ac48b20cddc81e02d767`
- Complete E15 profile input:
  `working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz`
- Profile input SHA-256:
  `0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621`
- Authoritative E15 pair input:
  `working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv`
- Pair input SHA-256:
  `ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e`

### Targeted row-31 sample

- Preregistration:
  `docs/research/integer-admissibility/cap-tower-first-return/ctf-green-order-targeted-preregistration.md`
- Preregistration SHA-256:
  `0b015dee1914e5aaa57d112710b93b386969c51964d31d18333a4d14c534d550`

## Probe implementations and focused tests

| role | repository path | SHA-256 |
|---|---|---|
| conditioned-incidence tool | `tools/probe_ctf_conditioned_incidence.py` | `fe702b8d2b344898065a7808aded379a1667602b526829c3f60d0806e5cbe150` |
| conditioned-incidence test | `tests/test_probe_ctf_conditioned_incidence.py` | `07b6c244aefb95d8a45ea6c98bffbda347b24ae447ac9a2cc8a75d25f21e4380` |
| Green/charged tool | `tools/probe_ctf_green_charged.py` | `6adefa130c3d19907d9d920fe723155dbb5d98f3b3e7c89560d440ae9cc5555e` |
| Green/charged test | `tests/test_probe_ctf_green_charged.py` | `3d196f86f2db2823343cb71d75c3f2ba24aaeb0865e3873358d7de0d802051c4` |
| targeted sampler tool | `tools/probe_ctf_green_sampler.py` | `2d2ad0defb3f4df0f936a9c0c999a40832ca7b005bcbe805d9f4c22c45dbafa5` |
| targeted sampler test | `tests/test_probe_ctf_green_sampler.py` | `6c7fec6b25129a75a73e03bc3ec18c111da21e7c39fb4bc5cf215903718e17ed` |

Focused validation commands:

```text
.venv/bin/pytest tests/test_probe_ctf_conditioned_incidence.py -v
.venv/bin/pytest tests/test_probe_ctf_green_charged.py -v
.venv/bin/pytest tests/test_probe_ctf_green_sampler.py -v
.venv/bin/ruff check tools/probe_ctf_conditioned_incidence.py tests/test_probe_ctf_conditioned_incidence.py tools/probe_ctf_green_charged.py tests/test_probe_ctf_green_charged.py tools/probe_ctf_green_sampler.py tests/test_probe_ctf_green_sampler.py
```

## Conditioned-incidence artifacts

- Launcher:
  `working_data/cap_tower_first_return/run_ctf_conditioned_incidence_20260730.zsh`
- Run summary:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_summary.md`
- Metadata:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_metadata.json`
- Checkpoint:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_checkpoint.json`
- Projected-zero records:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_projected_zero_profiles.csv`
- Divisor aggregates:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_divisor_aggregates.csv`
- Largest-factor projected zeros:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_large_factor_zero_profiles.csv`
- Largest-factor raw-cap collisions:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_large_factor_raw_cap_collisions.csv`
- Row-$(27,17)$ ladder records:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_row_27_ladder_profiles.csv`
- Row-$(27,17)$ ladder aggregates:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_row_27_ladder_aggregates.csv`
- Inclusion-minimal projected zeros:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_minimal_qzero_profiles.csv`
- Events:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_events.jsonl`
- Empty failure stream:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730_failures.jsonl`
- Process log:
  `working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730.log`

Detached launch command:

```text
screen -dmS ctf-cond-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_conditioned_incidence_20260730.zsh
```

## Green/charged artifacts

- Launcher:
  `working_data/cap_tower_first_return/run_ctf_green_charged_20260730.zsh`
- Run summary:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_summary.md`
- Metadata:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_metadata.json`
- Checkpoint:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_checkpoint.json`
- Pair metrics:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_pairs.csv`
- Standard-node records:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_standard_nodes.csv`
- First-return records:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_return_intervals.jsonl`
- Green falsifier records:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_green_falsifiers.csv`
- Row aggregates:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_rows.csv`
- Events:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_events.jsonl`
- Empty failure stream:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730_failures.jsonl`
- Process log:
  `working_data/cap_tower_first_return/ctf_green_charged_20260730.log`

Detached launch command:

```text
screen -dmS ctf-green-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_green_charged_20260730.zsh
```

## Targeted row-31 sampler artifacts

- Launcher:
  `working_data/cap_tower_first_return/run_ctf_green_sampler_20260730.zsh`
- Run summary:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_summary.md`
- Metadata:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_metadata.json`
- Checkpoint:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_checkpoint.json`
- Accepted-profile records:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_profiles.csv`
- Accepted-profile records SHA-256:
  `1179f98741b0912a95c678a748fe489c645784d593ba81053ae4ea64e2532ecb`
- Neutral-pair records:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_pairs.csv`
- Falsifier records:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_falsifiers.jsonl`
- Events:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_events.jsonl`
- Empty failure stream:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730_failures.jsonl`
- Process log:
  `working_data/cap_tower_first_return/ctf_green_sampler_20260730.log`

Detached launch command:

```text
screen -dmS ctf-green31-20260730 /bin/zsh working_data/cap_tower_first_return/run_ctf_green_sampler_20260730.zsh
```

## Artifact and launcher hashes

| artifact | SHA-256 |
|---|---|
| factual multi-run summary | `42d6ecc0de0b405e27cf78fe171c9be7cd9f54da39c13284e225fcb572d9bb8d` |
| conditioned metadata | `4013a70c08af6d2ad7ace8703f928985eb51742bc3e73be73c7e64e79dc1b06e` |
| Green/charged metadata | `3b299f558afbc69abd86a4e7d73f2f7607147b4b98711f506cfbf89c8068d310` |
| targeted sampler metadata | `e25e9f2657a229c94a252aba7a9ddb8997a6243da577f1eb27fe971b4d87c0a7` |
| conditioned launcher | `ae3f432e53c6e3a5b9455fc64d657fd23de4e07d6e0059ff9ff938b579a03831` |
| Green/charged launcher | `3ae8bb07e0e2e9ac3bd99378372337264208c5ca2ee12f25894a075b2acfa12e` |
| targeted sampler launcher | `5626c255d8c3975b8b7b10761cc38a48551d8bde6ab625545ed8a9764acf0c89` |

## Prompt validation commands

```text
.venv/bin/python tools/repair_math.py --check docs/research/integer-admissibility/cap-tower-first-return/prompts/ctf-rapid-cycle-review-2026-07-30.md docs/research/integer-admissibility/cap-tower-first-return/prompts/ctf-rapid-cycle-review-2026-07-30-provenance.md
rg -n 'working_data/|docs/|tools/|tests/|/Users/' docs/research/integer-admissibility/cap-tower-first-return/prompts/ctf-rapid-cycle-review-2026-07-30.md
```
