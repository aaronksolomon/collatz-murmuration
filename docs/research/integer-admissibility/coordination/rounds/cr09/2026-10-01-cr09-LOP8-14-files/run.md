# LOP8/14 two-incoming-excursion run

## Preregistration

Authority: continuing the maintainer-authorized bounded fixed-root phase work
while the ten resumed agents research their existing tasks. No paid call,
main E1/E2, new roots, global word search or completed recurrence.

Mathematics: LOP8/14 two-excursion gate, derived by OTTR9 and independently
accepted by IBEX9. CBR-R20.5 and AOP-R13 retain the composed exact incoming
cylinder. Use the same row `(217976794617,137528045312,80448749305)`.

Input: unchanged LOP8/13 `results/roots.jsonl`, SHA256
`0a8bda5921f5c74b1b16b312a94a6940f6c7a52dabc927878a1dae664a1d9ab4`.
Reuse its 30 first-stage rejections without redoing those tests. Extend all
65 retained types at 34 roots. For each nearest pair `(a1,h1)`, enumerate
`1<=a2<=min(85,floor(6u/z)-a1)` and `h2=1,2,3`; first test the combined
canonical height, then the exact composed ternary congruence. The bound
`a1+a2<=10` follows from the retained gap total at most six, not a sampling
choice. Preserve every surviving extended type and per-root first-failure
counters; retain separate roots and original outgoing types.

At most 64 input records and 1755 extension checks; one worker and external
10-second ceiling. Stream/flush every root record. No random seed, dependency
installation, sampled new root or physical-state assignment. A failed input
hash/coverage check stops; no automatic widening or retry of the research run.

Outcome: roots with no extended type reject only for the stated P3 local
model. Survivors are not full fibers, Hall certificates, exact J2 witnesses
or cycles. Compare to the independently proved mod-nine classification;
disagreement is an error to investigate, not evidence of a new phenomenon.

Independent control: reconstruct the valuation word of the two excursions
and evaluate the CBR-R20.5 affine numerator directly, rather than importing
the worker's eliminated congruence. Check suffix heights, extension coverage,
original-type inclusion, mod-nine classification and all summary counts.
These are new-predicate saved-data checks; original scalar/R20/one-excursion
computations are not repeated.

Raw directory: `working_data/LOP8/cr09-two-excursions-20261001/` with
`roots.jsonl`, `summary.json`, `process_status.json`, `run.log`.
Screen: `cr09_lop8_two_excursions`, fresh directory required before log
redirection. Compact output goes to `results/`. Python 3.12.4, standard
library only. Hashes, command, code review and outcome follow below.

## Prelaunch identity and review

OTTR9 derived the local classification; IBEX9 independently accepted its
congruence, necessity/sufficiency and gap-bound scope. LOP8 checked the
elimination and mod-nine arithmetic. OTTR9 separately accepted worker/checker
coverage and preservation. Its counter-label correction is applied: the
checker reports extension candidates, including height-rejected candidates,
not an inflated count of word-congruence evaluations. Explicit-file Ruff
passes after this label-only correction.

Frozen identities:
- `code/two_excursions.py` SHA256 `9aa3afae7c596fd45f28538ac3bf51a0f7fcbc79a04711f5b7114f2963a11bc9`
- `code/verify_two.py` SHA256 `68713fdacfadc142f6a7446fad1976a025b801a780511106a81413dea7e784ec`
- `code/run_guard.py` SHA256 `fa559116363ccca6b636385ddc8a409f4a65f68d86ed71d9b9b7a1b4001e037e`
- `code/launch.sh` SHA256 `dedfe5523fdd9430abcc87312bc4ee7556458516a5fec18c0e62ae6b5d557b99`

Exact launch:

```bash
screen -dmS cr09_lop8_two_excursions /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/launch.sh
```

Status: inspect the registered `process_status.json`, `summary.json` and
`run.log`; preserve partial rows on a cap or nonzero outcome.

## Completion and review

Launched from source `a65b85f2` with the registered hashes, completed exit 0
within the ten-second cap. Reused 30 prior rejections. Among 34 prior local
survivors, six newly reject and 28 retain 95 extended types. Checked 1698
extension candidates, within the 1755 cap; no neighboring states assigned or
full fibers tested. The independent chronological-word checker passes on raw
and copied output and confirms the mod-nine classification. No old probe
was rerun and no new root was sampled.

Durable evidence: [root records](results/roots.jsonl),
[summary](results/summary.json), [process status](results/process_status.json),
[independent validation](results/verification.json). Raw log is local-only
at the registered ignored path. Reproduce the saved-data check:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/verify_two.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-13-files/results/roots.jsonl docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/results
```

Output SHA256:
- `roots.jsonl`: `66bb3de81ab21cced5febf3aaf8ef8269c5339b70e1368393d90e1098c03bede`
- `summary.json`: `611714e147c0434f9fca591671733e6742199b7dc087a2ad2c6362f89aff27bb`
- `process_status.json`: `2d1c78c98732ae1f83a5dda37c86203cd3cd7c05b7816ed2405af3e8e904dea7`
- `verification.json`: `fa094c5023279af72c188767c37a495cd1bc9eddfb439b254700db36e6bcf6ab`

## P3 gap-three budget pass — preregistration

Class: new necessary-predicate pass over saved data; no root search or rerun
of the two-excursion computation. Source is the frozen `results/roots.jsonl`,
SHA256 `66bb3de81ab21cced5febf3aaf8ef8269c5339b70e1368393d90e1098c03bede`.
Scope is exactly its 64 rows and 95 retained types. P3.8–9 introduces
R=floor(Delta/2) symbols in {2,3} with total mass Delta, hence at most
one 3 globally. OTTR9 independently accepted this source import and the
three terminal gaps' distinctness: a1+a2+k<=95<<u. Filter by at most one
of h1,h2,h_plus equal to 3. Preserve kept and rejected types, previous
status, root counts and complete counters; do not claim full realization.
The earlier mod-nine equivalence retains its alphabet-only scope.

One worker, external ten-second cap, no randomness, widening or automatic
retry. Favored outcome: any newly empty root rejects P3 locally. Adverse/null:
retain the complete remaining local types and route their exact restrictions
to RUNE/CIR. All preceding rejections are reused. Hash/coverage failure stops.
Independent saved-data verification will check the exact type partition and
counts via pairwise exclusion of two 3-valued terminal gaps, including r0.

Raw directory: `working_data/LOP8/cr09-gap3-budget-20261001/` (fresh).
Durable compact output: `gap-budget-results/`. Python 3.12.4, standard
library. Screen `cr09_lop8_gap3_budget`; exact command:

```bash
screen -dmS cr09_lop8_gap3_budget /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/gap_budget_launch.sh
```

Inspect `process_status.json`, `summary.json` and `run.log` under the raw
directory. Partial JSONL rows and logs survive timeout/failure. Explicit-file
Ruff passes. Frozen code hashes:
- `code/gap_budget.py`: `0be69730a15be43e6441a0c5c6fb8a445127082782a112da39f2f45859573cad`
- `code/gap_budget_guard.py`: `fe7087b64c7a1e7cc5b180e003947faf78ba701e7f34774e19dca61f921bda57`
- `code/gap_budget_launch.sh`: `f227440261bf6dc309eb62037e1464e163c7c4ec83c7519a23f07d1163d5af92`

IBEX9 independently reviewed the three budget-pass code files before launch:
input pin/coverage, exact partition, distinct-position guard, original status,
exclusive output and external cap are accepted. Its requested prerequisite
(the separate preregistration above) is present before execution. In this
pass `prior_rejected` counts all 36 input-empty roots: the original 30 plus
six two-excursion rejections. It does not retest either preceding stage.

### Budget-pass completion

Launched from `461034cc` with the registered frozen code and data. Completed
exit 0 within the cap. All 64 roots and 95 types were partitioned; the
independent pairwise forbidden-pair check verifies every type and all counts.
Reused 36 rejections, newly rejected 0 roots, retained 28 roots and 79 types; removed 16 types. No new roots or states.

Durable evidence: `gap-budget-results/{roots.jsonl,summary.json,process_status.json,verification.json}`. Raw log remains local-only at the registered path. Output identities:
- `process_status.json`: `8486d1ebbb9dda6ba5fe4f2dd97babc3677baa4f6e36d71b526dfd5ed215cc1f`
- `roots.jsonl`: `6d70ebef97f9a5c7fc5987549bb90480bf32816b12b73dcfa707e876a5afba57`
- `summary.json`: `b041a90151ec7930bcbfc70a5aa949b1c490f63330ac3f022ddc8243b53ed81d`
- `verification.json`: `d2f3827158f07ae96c662854f1d8ffccd8e0cf9ffdf73738eaa5c76eae038337`

IBEX9 delivered a standalone independent verifier and ran it successfully
against the durable output (exit 0); explicit-file Ruff passed. It checks
root coverage, full payload partition, source hash, source status, every
counter, distinct-gap bound and the distinguished root. LOP8 inspected the
checker. Reuse this saved-data verification; no research rerun is needed.

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/code/verify_gap_budget.py docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/results/roots.jsonl docs/research/integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-14-files/gap-budget-results
```
Checker SHA256: `f0ca83f21c08a510c69512acda5c357af7e221dc6ded31e859aa595d7629661c`.
